# gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:36:54Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "R", 
    "RentalVehiclePreview", 
    "VEHPREVIEW_CONSTANTS", 
    "VehiclePreview", 
    "VehiclePreviewBottomPanelRental", 
    "VehiclePreviewBottomPanelWotPlusMeta", 
    "absolute_import", 
    "backport", 
    "formatDate", 
    "future_async", 
    "g_currentPreviewVehicle", 
    "getIconResourceName", 
    "getNationLessName", 
    "showRentProductOverlay", 
    "showTelecomRentDialog"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.RentalVehiclePreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setBottomPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.RentalVehiclePreview.setBottomPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.RentalVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/rental_vehicle_preview.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VEHPREVIEW_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_VehiclePreview__comparisonBasket", 
    "_VehiclePreview__fullUpdate", 
    "_VehiclePreview__getInfoPanelListDescription", 
    "_VehiclePreview__guiLoader", 
    "_VehiclePreview__handleWindowClose", 
    "_VehiclePreview__heroTanksControl", 
    "_VehiclePreview__onCompareBasketChanged", 
    "_VehiclePreview__onHangarCreateOrRefresh", 
    "_VehiclePreview__onOfferChanged", 
    "_VehiclePreview__onVehicleChanged", 
    "_VehiclePreview__onVehicleLoading", 
    "_VehiclePreview__onViewLoaded", 
    "_VehiclePreview__prepareItems", 
    "_VehiclePreview__settingsCore", 
    "_VehiclePreview__updateCrewTabLabel", 
    "_VehiclePreview__updateHeaderData", 
    "_VehiclePreview__updateModuleBullet", 
    "_VehiclePreview__updateTabsData", 
    "_createSelectableLogic", 
    "_dispose", 
    "_fade3DEntityAndHideTT", 
    "_getData", 
    "_getPrbEntityType", 
    "_hangarSpace", 
    "_highlight3DEntityAndShowTT", 
    "_itemsCache", 
    "_onInventoryChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_processBackClick", 
    "_resetPostProgressionBullet", 
    "closeView", 
    "handleSelectedEntityUpdated", 
    "onBackClick", 
    "onCompareClick", 
    "onGoToPostProgressionClick", 
    "onOpenInfoTab", 
    "setBottomPanel", 
    "setTopPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView", 
    "gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged

- Kind: method
- Signature: (self, changedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading

- Kind: method
- Signature: (self, ctxEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctxEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__prepareItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._createSelectableLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._fade3DEntityAndHideTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._onInventoryChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._processBackClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._resetPostProgressionBullet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.handleSelectedEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.onBackClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.onCompareClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.onGoToPostProgressionClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.onOpenInfoTab

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.setBottomPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.setTopPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehiclePreviewBottomPanelRental__purchaseSubRent", 
    "_populate", 
    "onRentClick", 
    "setOffers"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelWotPlusMeta.VehiclePreviewBottomPanelWotPlusMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental._VehiclePreviewBottomPanelRental__purchaseSubRent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/rental_vehicle_preview.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental.onRentClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/rental_vehicle_preview.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental.setOffers

- Kind: method
- Signature: (self, offers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/rental_vehicle_preview.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelWotPlusMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setDataS", 
    "onRentClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelWotPlusMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelWotPlusMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehiclePreviewBottomPanelWotPlusMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelWotPlusMeta.onRentClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelWotPlusMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehiclePreviewBottomPanelWotPlusMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.formatDate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ts", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "--"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/formaters.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.getIconResourceName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.getNationLessName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.showRentProductOverlay

- Kind: function
- Signature: (params=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shop.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.showTelecomRentDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.RentalVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.RentalVehiclePreview.setBottomPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.RentalVehiclePreview — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VEHPREVIEW_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental._VehiclePreviewBottomPanelRental__purchaseSubRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental.onRentClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental.setOffers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelRental — INHERITS → gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelWotPlusMeta.VehiclePreviewBottomPanelWotPlusMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelWotPlusMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelWotPlusMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelWotPlusMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelWotPlusMeta.onRentClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreviewBottomPanelWotPlusMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__prepareItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._createSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._fade3DEntityAndHideTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._getPrbEntityType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._onInventoryChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._processBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview._resetPostProgressionBullet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.handleSelectedEntityUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.onCompareClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.onGoToPostProgressionClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.onOpenInfoTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.setBottomPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview.setTopPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — INHERITS → gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview.VehiclePreview — INHERITS → gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.rental_vehicle_preview — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:36:54Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 50 relationships.
