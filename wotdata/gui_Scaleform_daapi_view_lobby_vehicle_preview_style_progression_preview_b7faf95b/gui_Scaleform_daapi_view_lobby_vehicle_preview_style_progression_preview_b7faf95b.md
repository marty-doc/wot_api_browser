# gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:36:58Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "VEHPREVIEW_CONSTANTS", 
    "VehicleStylePreview", 
    "VehicleStyleProgressionPreview", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VEHPREVIEW_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_VehicleStylePreview__handleWindowClose", 
    "_VehicleStylePreview__hangarSpace", 
    "_VehicleStylePreview__heroTanksControl", 
    "_VehicleStylePreview__onHangarCreateOrRefresh", 
    "_VehicleStylePreview__onVehicleLoading", 
    "_createSelectableLogic", 
    "_dispose", 
    "_getAdditionalInfoVO", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "closeView", 
    "onBackClick", 
    "setTopPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView", 
    "gui.Scaleform.daapi.view.meta.VehicleBasePreviewMeta.VehicleBasePreviewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._VehicleStylePreview__handleWindowClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_preview.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._VehicleStylePreview__onHangarCreateOrRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_preview.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._VehicleStylePreview__onVehicleLoading

- Kind: method
- Signature: (self, ctxEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctxEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_preview.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._createSelectableLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_preview.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_preview.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._getAdditionalInfoVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_preview.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_preview.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_preview.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_preview.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview.onBackClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_preview.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview.setTopPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_preview.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_onRegisterFlashComponent", 
    "_populate", 
    "setBottomPanel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_progression_preview.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_progression_preview.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview.setBottomPanel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "linkage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/style_progression_preview.py", 
    "first_line": 15, 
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

- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VEHPREVIEW_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._VehicleStylePreview__handleWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._VehicleStylePreview__onHangarCreateOrRefresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._VehicleStylePreview__onVehicleLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._createSelectableLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._getAdditionalInfoVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview.onBackClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview.setTopPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview — INHERITS → gui.Scaleform.daapi.view.lobby.LobbySelectableView.LobbySelectableView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStylePreview — INHERITS → gui.Scaleform.daapi.view.meta.VehicleBasePreviewMeta.VehicleBasePreviewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview.setBottomPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.style_progression_preview.VehicleStyleProgressionPreview — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_preview.style_preview.VehicleStylePreview (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:36:58Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 18 relationships.
