# last_stand.gui.scaleform.daapi.view.battle.markers2d.manager runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.markers2d.manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:48Z
- Symbols: 98
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AreaMarker", 
    "AreaMarkerPlugin", 
    "Event", 
    "INVALID_MARKER_ID", 
    "INVALID_MARKER_SUBTYPE", 
    "INVALID_TARGET_ID", 
    "LSAreaMarker", 
    "LSAreaMarkerPlugin", 
    "LSEquipmentsMarkerPlugin", 
    "LSMarkersManager", 
    "LSVehicleMarkerPlugin", 
    "MarkerType", 
    "MarkersManager", 
    "absolute_import", 
    "findFirst", 
    "getSwfExtensionUrl", 
    "viewitems", 
    "viewvalues"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getBCMarkerType", 
    "getTargetID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker.getBCMarkerType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker.getTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.INVALID_MARKER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.INVALID_MARKER_SUBTYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.INVALID_TARGET_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "hasAnimation", 
    "setHasAnimation", 
    "setMarkerSubType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker.hasAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker.setHasAnimation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker.setMarkerSubType

- Kind: method
- Signature: (self, subType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getComponent", 
    "_onReplyFeedbackReceived", 
    "_setMarkerRepliesAndCheckState", 
    "getMarkerSubtype", 
    "removeMarkerAlwaysSticky", 
    "setHasAnimation", 
    "setMarkerAlwaysSticky", 
    "setMarkerSubType", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarkerPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin._getComponent

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin._onReplyFeedbackReceived

- Kind: method
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "replierID", 
      "markerType", 
      "oldReplyCount", 
      "newReplyCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin._setMarkerRepliesAndCheckState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "marker", 
      "count", 
      "isTargetForPlayer", 
      "checkState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.getMarkerSubtype

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.removeMarkerAlwaysSticky

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.setHasAnimation

- Kind: method
- Signature: (self, uniqueID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.setMarkerAlwaysSticky

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.setMarkerSubType

- Kind: method
- Signature: (self, uniqueID, subType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "subType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSEquipmentsMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_EQUIPMENT_MARKER_LINKAGE", 
    "LS_MARKERS", 
    "_getMarkerLinkage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSEquipmentsMarkerPlugin._getMarkerLinkage

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSEquipmentsMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/equipment_plugins.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "MARKERS_MANAGER_SWF", 
    "_setupPlugins", 
    "_updateMarkerStickyState", 
    "removeAlwaysStickyMarkerId", 
    "setAlwaysStickyMarkerId", 
    "setMarkerSticky"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager._updateMarkerStickyState

- Kind: method
- Signature: (self, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager.removeAlwaysStickyMarkerId

- Kind: method
- Signature: (self, markerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager.setAlwaysStickyMarkerId

- Kind: method
- Signature: (self, markerId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager.setMarkerSticky

- Kind: method
- Signature: (self, markerID, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "isSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/manager.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ICON_HIT_BLOCKED", 
    "IGNORE_FEEDBACKS", 
    "_LSVehicleMarkerPlugin__onVehicleBuffIconAdded", 
    "_LSVehicleMarkerPlugin__onVehicleInvulnerabilityChanged", 
    "_getActiveCommandTime", 
    "_getMarkerSymbol", 
    "_getVehicleClassTag", 
    "_getVehicleName", 
    "_hideVehicleMarker", 
    "_onClearObeliskMarker", 
    "_onVehicleFeedbackReceived", 
    "_restoreMarker", 
    "_setMarkerInitialState", 
    "fini", 
    "init", 
    "invalidateVehicleStatus", 
    "lsBattleGuiCtrl", 
    "vehicleStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleBuffIconAdded

- Kind: method
- Signature: (self, vehicleId, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleInvulnerabilityChanged

- Kind: method
- Signature: (self, vehicleID, isInvulnerable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isInvulnerable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getActiveCommandTime

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getMarkerSymbol

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getVehicleClassTag

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getVehicleName

- Kind: method
- Signature: (self, nameParts, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nameParts", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._hideVehicleMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._onClearObeliskMarker

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._restoreMarker

- Kind: method
- Signature: (self, marker, vProxy, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "marker", 
      "vProxy", 
      "vInfo", 
      "guiProps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._setMarkerInitialState

- Kind: method
- Signature: (self, marker, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.init

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin", 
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
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/vehicle_plugins.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.vehicleStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "markerTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_commands_consts.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "MARKERS_MANAGER_SWF", 
    "_MarkersManager__addCanvas", 
    "_MarkersManager__createPlugins", 
    "_MarkersManager__destroyPlugins", 
    "_MarkersManager__markerWasHovered", 
    "_MarkersManager__onBattleCommunicationSettingsChanged", 
    "_MarkersManager__removeCanvas", 
    "_MarkersManager__setMarkerDuration", 
    "_MarkersManager__setPlugin", 
    "_createCanvas", 
    "_dispose", 
    "_isMarkerHoveringEnabled", 
    "_populate", 
    "_setupPlugins", 
    "_updateMarkerStickyState", 
    "battleCommunications", 
    "canvas", 
    "createExternalComponent", 
    "createMarker", 
    "destroyMarker", 
    "gameplayLogic", 
    "getCurrentlyAimedAtMarkerIDAndType", 
    "getPlugin", 
    "guiSessionProvider", 
    "invokeMarker", 
    "isIBCEnabled", 
    "isStickyEnabled", 
    "markerIds", 
    "onMarkerBeingHovered", 
    "setActiveCameraAimOffset", 
    "setColorBlindFlag", 
    "setColorsSchemes", 
    "setIsPivotAtCameraForMarkers", 
    "setMarkerActive", 
    "setMarkerBoundCheckEnabled", 
    "setMarkerCullPlanarEnabled", 
    "setMarkerLocationOffset", 
    "setMarkerMatrix", 
    "setMarkerMinScale", 
    "setMarkerObjectInFocus", 
    "setMarkerRenderInfo", 
    "setMarkerSettings", 
    "setMarkerSticky", 
    "setScaleProps", 
    "setShowExInfoFlag", 
    "setablePluginsDict", 
    "startPlugins", 
    "stopPlugins", 
    "updateCameraAimOffset"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.external_components.ExternalFlashComponent", 
    "gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta", 
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__addCanvas

- Kind: method
- Signature: (self, sessionProvider, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sessionProvider", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__createPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__destroyPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__markerWasHovered

- Kind: method
- Signature: (self, isHovered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isHovered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__removeCanvas

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__setMarkerDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__setPlugin

- Kind: method
- Signature: (self, pluginName, startPlugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pluginName", 
      "startPlugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._createCanvas

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._isMarkerHoveringEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._updateMarkerStickyState

- Kind: method
- Signature: (self, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.canvas

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.createExternalComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.createMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "symbol", 
      "matrixProvider", 
      "active", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      "CommonMarkerType.NORMAL"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.destroyMarker

- Kind: method
- Signature: (self, markerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.getPlugin

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.invokeMarker

- Kind: method
- Signature: (self, markerID, *signature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.isIBCEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.isStickyEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.markerIds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.onMarkerBeingHovered

- Kind: method
- Signature: (self, isHovered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isHovered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setActiveCameraAimOffset

- Kind: method
- Signature: (self, aimOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aimOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setColorBlindFlag

- Kind: method
- Signature: (self, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isColorBlind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setColorsSchemes

- Kind: method
- Signature: (self, defaultSchemes, colorBlindSchemes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "defaultSchemes", 
      "colorBlindSchemes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setIsPivotAtCameraForMarkers

- Kind: method
- Signature: (self, isPivotAtCamera)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPivotAtCamera"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerActive

- Kind: method
- Signature: (self, markerID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerBoundCheckEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerCullPlanarEnabled

- Kind: method
- Signature: (self, markerID, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerLocationOffset

- Kind: method
- Signature: (self, markerID, minYOffset, maxYOffset, distanceForMinYOffset, maxBoost, boostStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "markerID", 
      "minYOffset", 
      "maxYOffset", 
      "distanceForMinYOffset", 
      "maxBoost", 
      "boostStart"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerMatrix

- Kind: method
- Signature: (self, markerID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerMinScale

- Kind: method
- Signature: (self, markerID, minScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "minScale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerObjectInFocus

- Kind: method
- Signature: (self, markerID, inFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "inFocus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerRenderInfo

- Kind: method
- Signature: (self, markerID, minScale, bounds, innerBounds, cullDistance, markerBoundsScale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "markerID", 
      "minScale", 
      "bounds", 
      "innerBounds", 
      "cullDistance", 
      "markerBoundsScale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerSettings", 
      "notify"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerSticky

- Kind: method
- Signature: (self, markerID, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "markerID", 
      "isSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setScaleProps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "minScale", 
      "maxScale", 
      "defScale", 
      "speed"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "40", 
      "100", 
      "100", 
      "3.0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setShowExInfoFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.startPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.stopPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.updateCameraAimOffset

- Kind: method
- Signature: (self, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/manager.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.getSwfExtensionUrl

- Kind: function
- Signature: (extension, swf)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extension", 
      "swf"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.viewitems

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

### last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.viewvalues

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
    "first_line": 296, 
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

- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.BaseAreaMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker.getBCMarkerType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker.getTargetID (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.AreaMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin._getComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin._onReplyFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin._setMarkerRepliesAndCheckState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.getMarkerSubtype (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.removeMarkerAlwaysSticky (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.setHasAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.setMarkerAlwaysSticky (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.setMarkerSubType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.AreaMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker.hasAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker.setHasAnimation (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker.setMarkerSubType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSAreaMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSEquipmentsMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSEquipmentsMarkerPlugin._getMarkerLinkage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSEquipmentsMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.EquipmentsMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager._setupPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager._updateMarkerStickyState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager.removeAlwaysStickyMarkerId (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager.setAlwaysStickyMarkerId (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager.setMarkerSticky (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSMarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleBuffIconAdded (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._LSVehicleMarkerPlugin__onVehicleInvulnerabilityChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getActiveCommandTime (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getMarkerSymbol (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getVehicleClassTag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._getVehicleName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._hideVehicleMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._onClearObeliskMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._restoreMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin._setMarkerInitialState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.init (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.invalidateVehicleStatus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin.vehicleStats (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.LSVehicleMarkerPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.vehicle_plugins.RespawnableVehicleMarkerPlugin (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType.getEnumValueByName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__addCanvas (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__createPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__destroyPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__markerWasHovered (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__onBattleCommunicationSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__removeCanvas (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__setMarkerDuration (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._MarkersManager__setPlugin (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._createCanvas (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._setupPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._updateMarkerStickyState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.createExternalComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.createMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.destroyMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.getCurrentlyAimedAtMarkerIDAndType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.getPlugin (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.invokeMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.onMarkerBeingHovered (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setActiveCameraAimOffset (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setColorBlindFlag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setColorsSchemes (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setIsPivotAtCameraForMarkers (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerActive (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerBoundCheckEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerCullPlanarEnabled (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerLocationOffset (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerMatrix (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerMinScale (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerObjectInFocus (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerRenderInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setMarkerSticky (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setScaleProps (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.setShowExInfoFlag (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.startPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.stopPlugins (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.updateCameraAimOffset (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager._isMarkerHoveringEnabled (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.canvas (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.isIBCEnabled (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.isStickyEnabled (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager.markerIds (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.IMarkersManager (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — INHERITS → gui.Scaleform.daapi.view.external_components.ExternalFlashComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — INHERITS → gui.Scaleform.daapi.view.meta.VehicleMarkersManagerMeta.VehicleMarkersManagerMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager.MarkersManager — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.manager — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:48Z | runtime_introspection | Read-only REPL inventory: 98 symbols and 94 relationships.
