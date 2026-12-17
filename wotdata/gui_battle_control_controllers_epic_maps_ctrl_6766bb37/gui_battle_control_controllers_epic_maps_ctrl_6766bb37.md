# gui.battle_control.controllers.epic_maps_ctrl runtime API

- Module: gui.battle_control.controllers.epic_maps_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:15Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.epic_maps_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CommandMapping", 
    "DefaultMapsController", 
    "EpicMapsController", 
    "Event", 
    "INVALID_VEHICLE_POSITION", 
    "Math", 
    "absolute_import", 
    "gui_event_dispatcher"
  ]
}

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "clearViewComponents", 
    "getControllerID", 
    "getMinimapCellIdByPosition", 
    "getMinimapCellNameById", 
    "getMinimapPositionById", 
    "hasMinimapGrid", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/default_maps_ctrl.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/default_maps_ctrl.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getMinimapCellIdByPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/default_maps_ctrl.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getMinimapCellNameById

- Kind: method
- Signature: (self, cellId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cellId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/default_maps_ctrl.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getMinimapPositionById

- Kind: method
- Signature: (self, cellId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cellId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/default_maps_ctrl.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.hasMinimapGrid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/default_maps_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/default_maps_ctrl.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/default_maps_ctrl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/default_maps_ctrl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clearViewComponents", 
    "getMinimapCenterPosition", 
    "getMinimapZoomMode", 
    "getVehiclePosition", 
    "overlayActive", 
    "overlayTriggered", 
    "overviewMapScreenVisible", 
    "overviewMapTriggered", 
    "setOverviewMapScreenVisibility", 
    "setViewComponents", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.default_maps_ctrl.DefaultMapsController"
  ]
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_maps_ctrl.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.getMinimapCenterPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_maps_ctrl.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.getMinimapZoomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_maps_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.getVehiclePosition

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_maps_ctrl.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overlayActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController"
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overlayTriggered

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_maps_ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overviewMapScreenVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController"
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overviewMapTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_maps_ctrl.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.setOverviewMapScreenVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_maps_ctrl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_maps_ctrl.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/epic_maps_ctrl.py", 
    "first_line": 39, 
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

- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getMinimapCellIdByPosition (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getMinimapCellNameById (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.getMinimapPositionById (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.hasMinimapGrid (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.DefaultMapsController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.getMinimapCenterPosition (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.getMinimapZoomMode (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.getVehiclePosition (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overlayTriggered (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overviewMapTriggered (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.setOverviewMapScreenVisibility (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController — DECLARES_METHOD → gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController — DECLARES_PROPERTY → gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overlayActive (Runtime property descriptor)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController — DECLARES_PROPERTY → gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController.overviewMapScreenVisible (Runtime property descriptor)
- gui.battle_control.controllers.epic_maps_ctrl.EpicMapsController — INHERITS → gui.battle_control.controllers.default_maps_ctrl.DefaultMapsController (Runtime class __bases__)
- gui.battle_control.controllers.epic_maps_ctrl — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.battle_control.controllers.epic_maps_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.epic_maps_ctrl — IMPORTS → Math (Runtime module namespace reference)
- gui.battle_control.controllers.epic_maps_ctrl — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:15Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 26 relationships.
