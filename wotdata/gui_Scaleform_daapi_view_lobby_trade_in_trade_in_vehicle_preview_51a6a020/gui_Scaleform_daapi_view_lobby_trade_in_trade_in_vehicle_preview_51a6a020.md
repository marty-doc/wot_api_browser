# gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview runtime API

- Module: gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:47Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "TradeInVehiclePreview", 
    "VEHPREVIEW_CONSTANTS", 
    "VehiclePreview", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.TradeInVehiclePreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_onRegisterFlashComponent", 
    "setBottomPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview"
  ]
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.TradeInVehiclePreview._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.TradeInVehiclePreview", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_vehicle_preview.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.TradeInVehiclePreview.setBottomPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.TradeInVehiclePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/trade_in/trade_in_vehicle_preview.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VEHPREVIEW_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview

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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged

- Kind: method
- Signature: (self, changedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading

- Kind: method
- Signature: (self, ctxEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__prepareItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._createSelectableLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._fade3DEntityAndHideTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._onInventoryChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._processBackClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._resetPostProgressionBullet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.handleSelectedEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.onBackClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.onCompareClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.onGoToPostProgressionClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.onOpenInfoTab

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.setBottomPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

### gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.setTopPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.TradeInVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.TradeInVehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.TradeInVehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.TradeInVehiclePreview.setBottomPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.TradeInVehiclePreview — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview.VehiclePreview (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VEHPREVIEW_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__fullUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__getInfoPanelListDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__handleWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__onCompareBasketChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__onHangarCreateOrRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__onOfferChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__onVehicleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__prepareItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__updateCrewTabLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__updateHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__updateModuleBullet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._VehiclePreview__updateTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._createSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._fade3DEntityAndHideTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._getPrbEntityType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._highlight3DEntityAndShowTT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._onInventoryChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._processBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview._resetPostProgressionBullet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.handleSelectedEntityUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.onCompareClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.onGoToPostProgressionClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.onOpenInfoTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.setBottomPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview.setTopPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — INHERITS → gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.trade_in.trade_in_vehicle_preview.VehiclePreview — INHERITS → gui.Scaleform.daapi.view.meta.VehiclePreviewMeta.VehiclePreviewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:47Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 39 relationships.
