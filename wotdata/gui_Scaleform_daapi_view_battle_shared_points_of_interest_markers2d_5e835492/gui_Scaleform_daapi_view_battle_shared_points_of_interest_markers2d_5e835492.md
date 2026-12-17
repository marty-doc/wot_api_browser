# gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:18Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "Math", 
    "POI_STATUS_UI_MAPPING", 
    "POI_TYPE_UI_MAPPING", 
    "PoiStateComponent", 
    "PoiStateUpdateMask", 
    "PoiStatus", 
    "PointsOfInterestListener", 
    "PointsOfInterestPlugin", 
    "_POI_MARKER_BOUNDS", 
    "_POI_MARKER_BOUNDS_MIN_SCALE", 
    "_POI_MARKER_CULL_DISTANCE", 
    "_POI_MARKER_INNER_BOUNDS", 
    "_POI_MARKER_MIN_SCALE", 
    "_POI_MARKER_POSITION_OFFSET", 
    "_POI_MARKER_SYMBOL", 
    "_logger", 
    "absolute_import", 
    "getPoiCooldownProgress", 
    "logging", 
    "plugins", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_invader", 
    "_progress", 
    "_status", 
    "_updatedFields", 
    "id", 
    "invader", 
    "progress", 
    "resetUpdatedFields", 
    "status", 
    "type", 
    "updatedFields"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.invader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.resetUpdatedFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/components.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.updatedFields

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateUpdateMask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "INVADER", 
    "NONE", 
    "PROGRESS", 
    "STATUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "CAPTURING", 
    "COOLDOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_poiStateQuery", 
    "_poiStateSystem", 
    "_poiVehicleState", 
    "_registerPoiListener", 
    "_unregisterPoiListener", 
    "onPoiAdded", 
    "onPoiEntered", 
    "onPoiLeft", 
    "onPoiRemoved", 
    "onProcessPoi"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._poiStateQuery

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._poiStateSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._poiVehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._registerPoiListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._unregisterPoiListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiAdded

- Kind: method
- Signature: (self, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiEntered

- Kind: method
- Signature: (self, poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiLeft

- Kind: method
- Signature: (self, poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiRemoved

- Kind: method
- Signature: (self, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onProcessPoi

- Kind: method
- Signature: (self, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/points_of_interest/mixins.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_PointsOfInterestPlugin__destroyMarkers", 
    "_PointsOfInterestPlugin__initMarkers", 
    "_PointsOfInterestPlugin__isMarkerActive", 
    "_PointsOfInterestPlugin__onBattleSessionStop", 
    "_PointsOfInterestPlugin__setPoiMarkerVisibility", 
    "_PointsOfInterestPlugin__updateCooldownProgress", 
    "_PointsOfInterestPlugin__updateProgress", 
    "_PointsOfInterestPlugin__updateStatus", 
    "_PointsOfInterestPlugin__updateTeam", 
    "_PointsOfInterestPlugin__updateType", 
    "onPoiAdded", 
    "onPoiEntered", 
    "onPoiLeft", 
    "onPoiRemoved", 
    "onProcessPoi", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "points_of_interest.mixins.PointsOfInterestListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__destroyMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__initMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__isMarkerActive

- Kind: method
- Signature: (self, poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__onBattleSessionStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__setPoiMarkerVisibility

- Kind: method
- Signature: (self, poiID, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "poiID", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateCooldownProgress

- Kind: method
- Signature: (self, markerID, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "poiState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateProgress

- Kind: method
- Signature: (self, markerID, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "poiState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateStatus

- Kind: method
- Signature: (self, markerID, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "poiState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateTeam

- Kind: method
- Signature: (self, markerID, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "poiState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateType

- Kind: method
- Signature: (self, markerID, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiAdded

- Kind: method
- Signature: (self, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiEntered

- Kind: method
- Signature: (self, poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiLeft

- Kind: method
- Signature: (self, poiID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiRemoved

- Kind: method
- Signature: (self, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onProcessPoi

- Kind: method
- Signature: (self, poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/markers2d.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d._POI_MARKER_CULL_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d._POI_MARKER_MIN_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d._POI_MARKER_SYMBOL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d._logger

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

### gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.getPoiCooldownProgress

- Kind: function
- Signature: (poiState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "poiState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/points_of_interest/poi_helpers.py", 
    "first_line": 14, 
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

- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.resetUpdatedFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.invader (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.progress (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.status (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent.updatedFields (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStateUpdateMask — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PoiStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._registerPoiListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._unregisterPoiListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onPoiRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener.onProcessPoi (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._poiStateQuery (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._poiStateSystem (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener._poiVehicleState (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__destroyMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__initMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__isMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__onBattleSessionStop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__setPoiMarkerVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateCooldownProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin._PointsOfInterestPlugin__updateType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onPoiRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.onProcessPoi (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d.PointsOfInterestPlugin — INHERITS → points_of_interest.mixins.PointsOfInterestListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d — IMPORTS → Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d — IMPORTS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.points_of_interest.markers2d — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:18Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 43 relationships.
