# gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:45Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AreaMarker", 
    "BaseMarkerController", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "IArenaVehiclesController", 
    "INVALID_TARGET_ID", 
    "MarkerGUIProvider", 
    "MarkerParamsFactory", 
    "TimeInterval", 
    "_logger", 
    "absolute_import", 
    "events", 
    "g_eventBus", 
    "listvalues", 
    "logging", 
    "partial", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "areaRadius", 
    "disappearingRadius", 
    "getDistanceToArea", 
    "reverseDisappearing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.areaRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.disappearingRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.getDistanceToArea

- Kind: method
- Signature: (self, observableVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observableVehiclePosition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.reverseDisappearing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_UPDATE_TICK_LENGTH", 
    "_attachGUIToMarkers", 
    "_checkGlobalVisibilityForMarker", 
    "_checkInitedPlugin", 
    "_clear", 
    "_handleGUIVisibility", 
    "_tickUpdate", 
    "addMarker", 
    "allMarkers", 
    "allMarkersID", 
    "checkStartTimer", 
    "checkStopTimer", 
    "createMarker", 
    "getMarkerById", 
    "getPluginID", 
    "hideMarkers", 
    "hideMarkersById", 
    "init", 
    "isMarkerActuallyVisible", 
    "removeAllMarkers", 
    "removeMarker", 
    "setMarkerMatrix", 
    "showMarkers", 
    "showMarkersById", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._attachGUIToMarkers

- Kind: method
- Signature: (self, markerID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._checkGlobalVisibilityForMarker

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._checkInitedPlugin

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._handleGUIVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._tickUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.addMarker

- Kind: method
- Signature: (self, marker, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.allMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.allMarkersID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.checkStartTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.checkStopTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.createMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "matrix", 
      "markerType", 
      "targetID", 
      "entity", 
      "clazz", 
      "visible", 
      "bitMask"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "<default:__builtin__.type>", 
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.getMarkerById

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.getPluginID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.hideMarkers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.hideMarkersById

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.isMarkerActuallyVisible

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.removeAllMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.removeMarker

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.setMarkerMatrix

- Kind: method
- Signature: (self, markerID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.showMarkers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unblock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.showMarkersById

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "unblock"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_controller.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "addVehicleInfo", 
    "getCtrlScope", 
    "invalidateArenaInfo", 
    "invalidateFogOfWarEnabledFlag", 
    "invalidateFogOfWarHiddenVehiclesFlag", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "invalidateVehiclesStats", 
    "updatePriorityChatCommand", 
    "updateTriggeredChatCommands", 
    "updateVehiclesInfo", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController", 
    "gui.battle_control.arena_info.interfaces.IContactsController"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateFogOfWarEnabledFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateVehiclesStats

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updatePriorityChatCommand

- Kind: method
- Signature: (self, vehicleID, chatCommand, durationMS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "chatCommand", 
      "durationMS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updateTriggeredChatCommands

- Kind: method
- Signature: (self, chatCommands, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chatCommands", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.INVALID_TARGET_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_MarkerGUIProvider__onComponentRegistered", 
    "_MarkerGUIProvider__onComponentUnregistered", 
    "clear", 
    "getFullscreenMapPlugin", 
    "getMarkers2DPlugin", 
    "getMinimapPlugin", 
    "getVehicleMarkerPlugin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider._MarkerGUIProvider__onComponentRegistered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_gui_provider.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider._MarkerGUIProvider__onComponentUnregistered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_gui_provider.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_gui_provider.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getFullscreenMapPlugin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_gui_provider.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getMarkers2DPlugin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_gui_provider.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getMinimapPlugin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_gui_provider.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getVehicleMarkerPlugin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_gui_provider.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MARKER_DATA", 
    "_readComponent", 
    "_readComponents", 
    "_readParams", 
    "buildBitMask", 
    "getMarkerParams", 
    "readConfigs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory._readComponent

- Kind: method
- Signature: (cls, section, componentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "section", 
      "componentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/marker_items.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory._readComponents

- Kind: method
- Signature: (cls, config, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "config", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/marker_items.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory._readParams

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/marker_items.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory.buildBitMask

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/marker_items.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory.getMarkerParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "matrix", 
      "markerStyle", 
      "bitMask"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "DEFAULT", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/marker_items.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory.readConfigs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "gui/component_marker_items.xml"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/marker_items.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TimeInterval__callbackID", 
    "_TimeInterval__interval", 
    "_TimeInterval__invoke", 
    "_TimeInterval__name", 
    "_TimeInterval__obj", 
    "isStarted", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval._TimeInterval__invoke

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/TimeInterval.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.listvalues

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.getDistanceToArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.areaRadius (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.disappearingRadius (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker.reverseDisappearing (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.AreaMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._attachGUIToMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._checkGlobalVisibilityForMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._checkInitedPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._handleGUIVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController._tickUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.addMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.checkStartTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.checkStopTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.getMarkerById (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.getPluginID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.hideMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.hideMarkersById (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.isMarkerActuallyVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.removeAllMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.removeMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.showMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.showMarkersById (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.allMarkers (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController.allMarkersID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.BaseMarkerController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.getCtrlScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateFogOfWarEnabledFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateFogOfWarHiddenVehiclesFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.invalidateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updatePriorityChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updateTriggeredChatCommands (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController.updateVehiclesStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.IArenaVehiclesController — INHERITS → gui.battle_control.arena_info.interfaces.IContactsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider._MarkerGUIProvider__onComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider._MarkerGUIProvider__onComponentUnregistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getFullscreenMapPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getMarkers2DPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getMinimapPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider.getVehicleMarkerPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerGUIProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory._readComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory._readComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory._readParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory.buildBitMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory.getMarkerParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory.readConfigs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.MarkerParamsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.isStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.restart (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.TimeInterval — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:45Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 74 relationships.
