# grinch.gui.battle_control.controllers.grinch_area_markers_controller runtime API

- Module: grinch.gui.battle_control.controllers.grinch_area_markers_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:55Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### grinch.gui.battle_control.controllers.grinch_area_markers_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AreaMarkersController", 
    "GrinchAreaMarkersController", 
    "absolute_import"
  ]
}

### grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_isMarkerActuallyVisibleImpl", 
    "_tickUpdate", 
    "getControllerID", 
    "getPluginID", 
    "isMarkerActuallyVisible", 
    "removeAllMarkers", 
    "sessionProvider", 
    "spaceLoadCompleted", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
  ]
}

### grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController._isMarkerActuallyVisibleImpl

- Kind: method
- Signature: (self, marker, distanceToArea)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController"
}

### grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController._tickUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController"
}

### grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController"
}

### grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.getPluginID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController"
}

### grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.isMarkerActuallyVisible

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController"
}

### grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.removeAllMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController"
}

### grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController"
}

### grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController"
}

### grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController"
}

### grinch.gui.battle_control.controllers.grinch_area_markers_controller.GrinchAreaMarkersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_UPDATE_TICK_LENGTH"
  ], 
  "bases": [
    "gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController — DECLARES_METHOD → grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController._isMarkerActuallyVisibleImpl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController — DECLARES_METHOD → grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController._tickUpdate (Runtime class dictionary)
- grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController — DECLARES_METHOD → grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.getControllerID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController — DECLARES_METHOD → grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.getPluginID (Runtime class dictionary)
- grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController — DECLARES_METHOD → grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.isMarkerActuallyVisible (Runtime class dictionary)
- grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController — DECLARES_METHOD → grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.removeAllMarkers (Runtime class dictionary)
- grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController — DECLARES_METHOD → grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.spaceLoadCompleted (Runtime class dictionary)
- grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController — DECLARES_METHOD → grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.startControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController — DECLARES_METHOD → grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController.stopControl (Runtime class dictionary)
- grinch.gui.battle_control.controllers.grinch_area_markers_controller.AreaMarkersController — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController (Runtime class __bases__)
- grinch.gui.battle_control.controllers.grinch_area_markers_controller.GrinchAreaMarkersController — INHERITS → gui.battle_control.controllers.area_marker_ctrl.AreaMarkersController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:55Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
