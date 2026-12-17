# frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:42Z
- Symbols: 380
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "BattleCarouselDataProvider", 
    "BattleCarouselFilter", 
    "BattleTankCarousel", 
    "BattleTankCarouselMeta", 
    "BigWorld", 
    "CarouselDataProvider", 
    "CarouselFilter", 
    "DEFAULT_VEHICLE_PLAY_LIST", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_CLIENT_2", 
    "Event", 
    "FILTER_KEYS", 
    "FLRentedCriteriaGroup", 
    "FL_RENT", 
    "FRONTLINE_BATTLE_VIEW_ALIASES", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IBattleSessionProvider", 
    "IEpicBattleMetaGameController", 
    "IGuiItemsFactory", 
    "IVehiclePlaylistsController", 
    "ItemsCollection", 
    "R", 
    "RES_ICONS", 
    "VEHICLE_LEVELS", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "VehicleData", 
    "_CAROUSEL_FILTERS", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getButtonsAssetPath", 
    "getEpicVehicleDataVO", 
    "getFilterSetupContexts", 
    "listvalues", 
    "logging", 
    "nations", 
    "respawn_utils", 
    "weakref"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_BattleCarouselDataProvider__buildSeparatorItems", 
    "_BattleCarouselDataProvider__calculateCountOfVehicleLevels", 
    "_BattleCarouselDataProvider__getVehLevelsUnlockInBattle", 
    "_BattleCarouselDataProvider__isVehicleLevelsFilterNeeded", 
    "_BattleCarouselDataProvider__vehPlaylistsCtrl", 
    "_buildVehicle", 
    "_buildVehicleItems", 
    "_getVehicleStats", 
    "_syncRandomStats", 
    "_vehicleComparisonKey", 
    "applyFilter", 
    "clear", 
    "collection", 
    "getAvailableLevels", 
    "getCurrentVehiclesCount", 
    "getIndexToScroll", 
    "getSelectedVehicle", 
    "getVehiclePlayList", 
    "getVisibleVehiclesIntCDs", 
    "hasRentedVehicles", 
    "selectVehicle", 
    "selectVehicleByID", 
    "sessionProvider", 
    "setShowStats", 
    "updateVehicleStates"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__buildSeparatorItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__calculateCountOfVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__getVehLevelsUnlockInBattle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__isVehicleLevelsFilterNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._buildVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._getVehicleStats

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._syncRandomStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._vehicleComparisonKey

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.applyFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceApply"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getAvailableLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getCurrentVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getIndexToScroll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getVehiclePlayList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getVisibleVehiclesIntCDs

- Kind: method
- Signature: (self, vehLevelsToScroll)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehLevelsToScroll"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.hasRentedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.selectVehicle

- Kind: method
- Signature: (self, filteredIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filteredIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.selectVehicleByID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.setShowStats

- Kind: method
- Signature: (self, showVehicleStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showVehicleStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.updateVehicleStates

- Kind: method
- Signature: (self, slotsStatesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotsStatesData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BattleCarouselFilter__epicController", 
    "_BattleCarouselFilter__vehiclePlaylistsCtrl", 
    "_setCriteriaGroups"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselFilter._setCriteriaGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_BattleTankCarousel__onViewLoaded", 
    "_BattleTankCarousel__vehiclePlaylistsCtrl", 
    "_DISABLED_FILTERS", 
    "_dispose", 
    "_getFilters", 
    "_getFiltersVisible", 
    "_getInitialFilterVO", 
    "_initDataProvider", 
    "_makeFilterVO", 
    "_populate", 
    "getCustomParams", 
    "getSelectedVehicle", 
    "getVehiclePlayList", 
    "hasRentedVehicles", 
    "latePopulate", 
    "resetPlaylistAndFilters", 
    "selectVehicleByID", 
    "sessionProvider", 
    "setFilter", 
    "show", 
    "sortVehicles", 
    "updateVehicleStates"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._BattleTankCarousel__onViewLoaded

- Kind: method
- Signature: (self, view, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._getFiltersVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._getInitialFilterVO

- Kind: method
- Signature: (self, contexts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contexts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._initDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._makeFilterVO

- Kind: method
- Signature: (cls, filterID, contexts, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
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
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.getCustomParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.getVehiclePlayList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.hasRentedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.latePopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.resetPlaylistAndFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.selectVehicleByID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.setFilter

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.sortVehicles

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.updateVehicleStates

- Kind: method
- Signature: (self, slotsStatesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotsStatesData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.as_scrollToSlotS

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.as_useExtendedCarouselS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.resetPlaylistAndFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.setFilter

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta", 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._CarouselDataProvider__resetSortedIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._CarouselDataProvider__updateCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._addCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._addVehicleItemsByCriteria

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._buildVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._filterByIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getAdditionalItemsIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getCachedSortedIndices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reverse"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getCurrentVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getFilteredVehicles

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getFrontAdditionalItemsIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getSortedIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getVehicleStats

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._setBaseCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._syncRandomStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._updateVehicleItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesCollection", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._vehicleComparisonKey

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.applyFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceApply"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.buildList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.findVehicleFilteredIndex

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.getCurrentVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.getRentPromotionVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.getTotalVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.hasBattleRoyaleVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.hasEventVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.hasRentedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.selectVehicle

- Kind: method
- Signature: (self, filteredIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filteredIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.setShowStats

- Kind: method
- Signature: (self, showVehicleStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showVehicleStats"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehiclesCDs", 
      "filterCriteria", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/vehicle_carousel/carousel_data_provider.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._CarouselFilter__getCurrentVehicleClasses

- Kind: method
- Signature: (self, updateDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updateDict"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._CarouselFilter__resetRoles

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._getFromServerStorage

- Kind: method
- Signature: (self, defaultFilters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultFilters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._saveToServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._setCriteriaGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter.switch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "save"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/filters/carousel_filter.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.DEFAULT_VEHICLE_PLAY_LIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.EPICBATTLE_CAROUSEL_FILTER_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.EPICBATTLE_CAROUSEL_FILTER_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.EPICBATTLE_CAROUSEL_FILTER_CLIENT_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FILTER_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BONUS", 
    "CAN_INSTALL_ATTACHMENTS", 
    "CLAN_RENTED", 
    "CRYSTALS", 
    "ELITE", 
    "EVENT", 
    "FAVORITE", 
    "FREE_XP_RESERVE", 
    "IGR", 
    "OWN_3D_STYLE", 
    "PREMIUM", 
    "RANKED", 
    "RENTED", 
    "SEARCH_NAME_VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isApplicableFor", 
    "update"
  ], 
  "bases": [
    "gui.filters.carousel_filter.RoleCriteriesGroup"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup.isApplicableFor

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel_filters.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup.update

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel_filters.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FL_RENT

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_protector", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_conditions", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FRONTLINE_BATTLE_VIEW_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FRONTLINE_BATTLE_TANK_CAROUSEL", 
    "FRONTLINE_CAROUSEL_FILTER_POPOVER", 
    "FRONTLINE_DEPLOYMENT_MAP", 
    "FRONTLINE_INGAME_RANK", 
    "FRONTLINE_MISSIONS_PANEL", 
    "FRONTLINE_MODIFICATION_PANEL", 
    "FRONTLINE_OVERVIEW_MAP_SCREEN", 
    "FRONTLINE_PLATOON_PANEL", 
    "FRONTLINE_RECOVERY_PANEL", 
    "FRONTLINE_REINFORCEMENT_PANEL", 
    "FRONTLINE_RESPAWN_AMMUNITION_PANEL", 
    "FRONTLINE_RESPAWN_VIEW", 
    "FRONTLINE_SCORE_PANEL", 
    "FRONTLINE_UPGRADE_PANEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 85, 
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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillIDArray", 
      "vehicleCD", 
      "callback", 
      "classVehs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cycleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reserve"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showDefaultTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "playerDBID", 
      "rated7x7Seasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "descriptor", 
      "proxy", 
      "extraData", 
      "receivedBadges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeIdx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDecrs", 
      "proxy"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lootBoxID", 
      "lootBoxConfig", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "itemType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "count", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "vehicle", 
      "dismissedAt", 
      "proxy", 
      "vehicleSlotIdx", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "tankmanDossierDescr", 
      "extDossier", 
      "playerDBID", 
      "currentVehicleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "state", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "typeCompDescr", 
      "proxy", 
      "extData", 
      "invData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "vehTypeCompDescr", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "clearModifiedPlaylist", 
    "createPlaylist", 
    "deletePlaylist", 
    "discardModifiedPlaylist", 
    "generateId", 
    "getPlaylistDataByID", 
    "getSelectedID", 
    "initPlayLists", 
    "isEnabled", 
    "isModifiedPlaylistChanged", 
    "iterPlaylists", 
    "onDirtyClean", 
    "onEnabledStatusChanged", 
    "onModifiedPlaylistDiscarded", 
    "onPlaylistSaved", 
    "saveModifiedPlaylist", 
    "setInitialModifiedPlaylist", 
    "setModifiedPlaylistChanged", 
    "setSelectedID", 
    "simplePlayListParser", 
    "updateModifiedPlaylist"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.clearModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.createPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.deletePlaylist

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plStrID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.discardModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.generateId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.getPlaylistDataByID

- Kind: method
- Signature: (self, plStrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plStrID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.getSelectedID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.initPlayLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.isModifiedPlaylistChanged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.iterPlaylists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.saveModifiedPlaylist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.setInitialModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.setModifiedPlaylistChanged

- Kind: method
- Signature: (self, isChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isChanged"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.setSelectedID

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.simplePlayListParser

- Kind: method
- Signature: (self, pStrData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pStrData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.updateModifiedPlaylist

- Kind: method
- Signature: (self, plStrID, playlistData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "plStrID", 
      "playlistData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.ItemsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.ItemsCollection.filter

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.ItemsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29813, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "totalParts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "filterName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tipNum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cardinality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "param", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "branchID", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "lootBoxType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "geometryName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "masteryLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iconType", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branchID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "id", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "decorationId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "vehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "type", 
      "isElite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "color_blind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleData__updateRespawnVehicles", 
    "dispose", 
    "getRawVehicleData", 
    "getVehicles", 
    "isSynced", 
    "itemsFactory", 
    "sessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData._VehicleData__updateRespawnVehicles

- Kind: method
- Signature: (self, vehs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.getRawVehicleData

- Kind: method
- Signature: (self, invID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.getVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.getButtonsAssetPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "button", 
      "extension"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ".png"
    ], 
    "filename": "scripts/client/gui/Scaleform/__init__.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.getEpicVehicleDataVO

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/battle/frontline_battle_carousel.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.getFilterSetupContexts

- Kind: function
- Signature: (xpRateMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xpRateMultiplier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/filter_contexts.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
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

- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__buildSeparatorItems (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__calculateCountOfVehicleLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__getVehLevelsUnlockInBattle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._BattleCarouselDataProvider__isVehicleLevelsFilterNeeded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._buildVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._buildVehicleItems (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._getVehicleStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._syncRandomStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.applyFilter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.clear (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getAvailableLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getCurrentVehiclesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getIndexToScroll (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getSelectedVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getVehiclePlayList (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.getVisibleVehiclesIntCDs (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.hasRentedVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.selectVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.selectVehicleByID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.setShowStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.updateVehicleStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider.collection (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselFilter — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselFilter._setCriteriaGroups (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleCarouselFilter — INHERITS → gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.as_scrollToSlotS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.as_useExtendedCarouselS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.resetPlaylistAndFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta.setFilter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarouselMeta — INHERITS → gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_environment.CarouselEnvironment (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._BattleTankCarousel__onViewLoaded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._getFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._getFiltersVisible (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._getInitialFilterVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._initDataProvider (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._makeFilterVO (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.getCustomParams (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.getSelectedVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.getVehiclePlayList (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.hasRentedVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.latePopulate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.resetPlaylistAndFilters (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.selectVehicleByID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.setFilter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.show (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.sortVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel.updateVehicleStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.BattleTankCarousel — INHERITS → frontline.gui.Scaleform.daapi.view.meta.BattleTankCarouselMeta.BattleTankCarouselMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._CarouselDataProvider__resetSortedIndices (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._CarouselDataProvider__updateCurrentVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._addCriteria (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._addVehicleItemsByCriteria (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._buildVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._buildVehicleItems (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._filterByIndices (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getAdditionalItemsIndexes (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getCachedSortedIndices (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getCurrentVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getFilteredVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getFrontAdditionalItemsIndexes (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getSortedIndices (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._getVehicleStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._syncRandomStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._updateVehicleItems (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.applyFilter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.buildList (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.clear (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.emptyItem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.findVehicleFilteredIndex (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.fini (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.getCurrentVehiclesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.getRentPromotionVehiclesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.getTotalVehiclesCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.hasBattleRoyaleVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.hasEventVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.hasRentedVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.selectVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.setShowStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.updateVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.collection (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider.filter (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._CarouselFilter__getCurrentVehicleClasses (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._CarouselFilter__resetRoles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._getFromServerStorage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._saveToServer (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter._setCriteriaGroups (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter.load (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter.save (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter.switch (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.CarouselFilter — INHERITS → gui.filters.carousel_filter._CarouselFilter (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FILTER_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup.isApplicableFor (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup.update (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FLRentedCriteriaGroup — INHERITS → gui.filters.carousel_filter.RoleCriteriesGroup (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.FRONTLINE_BATTLE_VIEW_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.clear (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createBadge (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createShell (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createTankman (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.clearModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.createPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.deletePlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.discardModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.generateId (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.getPlaylistDataByID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.getSelectedID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.initPlayLists (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.iterPlaylists (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.saveModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.setInitialModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.setModifiedPlaylistChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.setSelectedID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.simplePlayListParser (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.updateModifiedPlaylist (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.isEnabled (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController.isModifiedPlaylistChanged (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.IVehiclePlaylistsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.ItemsCollection — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.ItemsCollection.filter (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.ItemsCollection — INHERITS → __builtin__.dict (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterIconPath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBonusIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFilterLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFilterNation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getLevelIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getMapPath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getNationFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getResource (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSeasonImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTokenImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData._VehicleData__updateRespawnVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.getRawVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.getVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData.isSynced (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel.VehicleData — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel — EXPOSES_RUNTIME_INSTANCE → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Instance found in module global namespace)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel — IMPORTS → Event (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel — IMPORTS → gui.Scaleform.daapi.view.battle.shared.respawn.respawn_utils (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel — IMPORTS → logging (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel — IMPORTS → nations (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_carousel — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:42Z | runtime_introspection | Read-only REPL inventory: 380 symbols and 380 relationships.
