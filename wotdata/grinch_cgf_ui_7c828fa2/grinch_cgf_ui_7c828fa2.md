# grinch.cgf.ui runtime API

- Module: grinch.cgf.ui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:01Z
- Symbols: 115
- Resources: 0

## Runtime symbols

### grinch.cgf.ui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "AbilityEvent", 
    "AreaMarker", 
    "BigWorld", 
    "CGF", 
    "CapturablePointEvent", 
    "ComponentBitMask", 
    "ComponentProperty", 
    "DynamicAreaMarker", 
    "DynamicMinimapMarkerComponent", 
    "EVENT_BUS_SCOPE", 
    "EventPriority", 
    "GrinchCapturableMinimapMarker", 
    "GrinchCapturablePointComponent", 
    "GrinchDartStunMarker", 
    "GrinchDeployMarker", 
    "GrinchHomebaseMarker", 
    "GrinchHudCapturablePointSystem", 
    "GrinchHudDeployMarkerSystem", 
    "GrinchHudHomebaseMarkerSystem", 
    "GrinchHudMarkerSystem", 
    "GrinchHudMinimapSystem", 
    "GrinchHudRageUndeadMarkerSystem", 
    "GrinchMinimapMarker", 
    "GrinchOwnershipState", 
    "GrinchRageUndeadMarker", 
    "GrinchSonarMarker", 
    "HomebaseComponent", 
    "HomebaseMarkerEvent", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "Math", 
    "MinimapMarkerComponent", 
    "NULL_ENTITY_ID", 
    "RageAbilityEvent", 
    "StaticAreaMarker", 
    "StaticMinimapMarkerComponent", 
    "TurretDeployEvent", 
    "_BASE_TURRET_VEHICLE_NAME", 
    "_GrinchMarkerBase", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "getHomebaseMarkerTransform", 
    "getVehicleFromGO", 
    "logging", 
    "math_utils", 
    "registerComponent", 
    "weakref"
  ]
}

### grinch.cgf.ui.AbilityEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DART_STUN_MARK", 
    "SONAR_MARK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.cgf.ui.AreaMarker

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

### grinch.cgf.ui.AreaMarker.areaRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.AreaMarker"
}

### grinch.cgf.ui.AreaMarker.disappearingRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.AreaMarker"
}

### grinch.cgf.ui.AreaMarker.getDistanceToArea

- Kind: method
- Signature: (self, observableVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.AreaMarker", 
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

### grinch.cgf.ui.AreaMarker.reverseDisappearing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.AreaMarker"
}

### grinch.cgf.ui.CapturablePointEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CAPTURABLE_POINT_UPDATE", 
    "INIT_CAPTURABLE_POINT", 
    "UPDATE_REQUEST"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.cgf.ui.ComponentBitMask

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ANIM_SEQUENCE_MARKER", 
    "DIRECTION_INDICATOR", 
    "FULLSCREEN_MAP_MARKER", 
    "LIST", 
    "MARKER_2D", 
    "MINIMAP_MARKER", 
    "NONE", 
    "TERRAIN_MARKER"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### grinch.cgf.ui.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.ui.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.ComponentProperty"
}

### grinch.cgf.ui.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.ComponentProperty"
}

### grinch.cgf.ui.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.ui.ComponentProperty"
}

### grinch.cgf.ui.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.ui.ComponentProperty"
}

### grinch.cgf.ui.DynamicAreaMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "COMPONENT_CLASS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker"
  ]
}

### grinch.cgf.ui.DynamicMinimapMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_setupMarker"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

### grinch.cgf.ui.DynamicMinimapMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.DynamicMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### grinch.cgf.ui.EVENT_BUS_SCOPE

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

### grinch.cgf.ui.EventPriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT", 
    "HIGH", 
    "LOW", 
    "VERY_LOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.ui.GrinchCapturableMinimapMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "editorTitle", 
    "onUpdated"
  ], 
  "bases": [
    "grinch.cgf.ui.GrinchMinimapMarker"
  ]
}

### grinch.cgf.ui.GrinchCapturableMinimapMarker.onUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchCapturableMinimapMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchCapturablePointComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_onUpdateRequested", 
    "_sendEvent", 
    "calculateEstTimeLeft", 
    "calculatePercentage", 
    "calculatePointsPerSecond", 
    "capturablePointName", 
    "editorTitle", 
    "maxPoints", 
    "onDestroy", 
    "pointsForInvader", 
    "rollbackPoints", 
    "set_capturablePointOwnerTeam", 
    "set_currentPoints", 
    "set_invadersCount", 
    "set_invadingTeam", 
    "set_isContested", 
    "set_ownershipState", 
    "trigger"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent", 
    "GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr"
  ]
}

### grinch.cgf.ui.GrinchCapturablePointComponent._onUpdateRequested

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchCapturablePointComponent._sendEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchCapturablePointComponent.calculateEstTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchCapturablePointComponent.calculatePercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchCapturablePointComponent.calculatePointsPerSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchCapturablePointComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchCapturablePointComponent.set_capturablePointOwnerTeam

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.ui.GrinchCapturablePointComponent.set_currentPoints

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.ui.GrinchCapturablePointComponent.set_invadersCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.ui.GrinchCapturablePointComponent.set_invadingTeam

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.ui.GrinchCapturablePointComponent.set_isContested

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.ui.GrinchCapturablePointComponent.set_ownershipState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.ui.GrinchDartStunMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "grinch.cgf.ui._GrinchMarkerBase"
  ]
}

### grinch.cgf.ui.GrinchDeployMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "source"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.ui.GrinchHomebaseMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.ui.GrinchHudCapturablePointSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CapturablePointActivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.ui.GrinchHudCapturablePointSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudCapturablePointSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchHudDeployMarkerSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DeployMarkerActivated", 
    "DeployMarkerIterate", 
    "DeployMarkerRemoved", 
    "Reactions", 
    "_GrinchHudDeployMarkerSystem__sendDeployTimeLeft", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.ui.GrinchHudDeployMarkerSystem._GrinchHudDeployMarkerSystem__sendDeployTimeLeft

- Kind: method
- Signature: (vehicleID, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudDeployMarkerSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleID", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchHudDeployMarkerSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudDeployMarkerSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchHudDeployMarkerSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudDeployMarkerSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchHudHomebaseMarkerSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HomebaseAccess", 
    "HomebaseMarkerActivated", 
    "Reactions", 
    "_GrinchHudHomebaseMarkerSystem__onAddedHomebaseMarker", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.ui.GrinchHudHomebaseMarkerSystem._GrinchHudHomebaseMarkerSystem__onAddedHomebaseMarker

- Kind: method
- Signature: (self, go, transform)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudHomebaseMarkerSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "go", 
      "transform"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchHudHomebaseMarkerSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudHomebaseMarkerSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchHudMarkerSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DartStunMarkerActivated", 
    "DartStunMarkerRemoved", 
    "Reactions", 
    "SonarMarkerActivated", 
    "SonarMarkerRemoved", 
    "_checkAndHide", 
    "_checkAndShow", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.ui.GrinchHudMarkerSystem._checkAndHide

- Kind: method
- Signature: (self, marker, abilityEvtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudMarkerSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "abilityEvtID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchHudMarkerSystem._checkAndShow

- Kind: method
- Signature: (self, go, marker, abilityEvtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudMarkerSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "go", 
      "marker", 
      "abilityEvtID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchHudMarkerSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudMarkerSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchHudMinimapSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CapturableMarkerActivated", 
    "CapturableMarkerDeactivated", 
    "CapturableMarkerRemoved", 
    "MarkerActivated", 
    "MarkerDeactivated", 
    "MarkerRemoved", 
    "Reactions", 
    "_GrinchHudMinimapSystem__detachCapturableMarker", 
    "_GrinchHudMinimapSystem__guiSessionProvider", 
    "addMinimapMarker", 
    "removeMinimapMarker", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.ui.GrinchHudMinimapSystem._GrinchHudMinimapSystem__detachCapturableMarker

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudMinimapSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchHudMinimapSystem.addMinimapMarker

- Kind: method
- Signature: (self, marker, transform)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudMinimapSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "marker", 
      "transform"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchHudMinimapSystem.removeMinimapMarker

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudMinimapSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "marker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchHudMinimapSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudMinimapSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchHudRageUndeadMarkerSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Reactions", 
    "UndeadMarkerActivated", 
    "UndeadMarkerRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.ui.GrinchHudRageUndeadMarkerSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.GrinchHudRageUndeadMarkerSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.GrinchMinimapMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "areaRadius", 
    "category", 
    "container", 
    "disappearanceRadius", 
    "domain", 
    "editorTitle", 
    "offset", 
    "onlyTranslation", 
    "reverseDisappearing", 
    "symbol", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.ui.GrinchOwnershipState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAPTURED", 
    "NEUTRAL", 
    "READY_FOR_RECAPTURING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch.cgf.ui.GrinchRageUndeadMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.ui.GrinchSonarMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "grinch.cgf.ui._GrinchMarkerBase"
  ]
}

### grinch.cgf.ui.HomebaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.ui.HomebaseMarkerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "HOMEBASE_MARKER_UPDATE"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.cgf.ui.IBattleSessionProvider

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

### grinch.cgf.ui.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

### grinch.cgf.ui.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

### grinch.cgf.ui.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

### grinch.cgf.ui.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

### grinch.cgf.ui.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

### grinch.cgf.ui.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider"
}

### grinch.cgf.ui.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.IBattleSessionProvider", 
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

### grinch.cgf.ui.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.cgf.ui.MinimapMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### grinch.cgf.ui.MinimapMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui.MinimapMarkerComponent"
}

### grinch.cgf.ui.NULL_ENTITY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.cgf.ui.RageAbilityEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VEHICLE_STATUS_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.cgf.ui.StaticAreaMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "COMPONENT_CLASS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker"
  ]
}

### grinch.cgf.ui.StaticMinimapMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_setupMarker"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

### grinch.cgf.ui.StaticMinimapMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui.StaticMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### grinch.cgf.ui.TurretDeployEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "TURRET_DEPLOY_TIME_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.cgf.ui._BASE_TURRET_VEHICLE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.cgf.ui._GrinchMarkerBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.ui._logger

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

### grinch.cgf.ui.getHomebaseMarkerTransform

- Kind: function
- Signature: (team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.getVehicleFromGO

- Kind: function
- Signature: (spaceID, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "spaceID", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/utils.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.ui.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- grinch.cgf.ui.AbilityEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.cgf.ui.AreaMarker — DECLARES_METHOD → grinch.cgf.ui.AreaMarker.getDistanceToArea (Runtime class dictionary)
- grinch.cgf.ui.AreaMarker — DECLARES_PROPERTY → grinch.cgf.ui.AreaMarker.areaRadius (Runtime property descriptor)
- grinch.cgf.ui.AreaMarker — DECLARES_PROPERTY → grinch.cgf.ui.AreaMarker.disappearingRadius (Runtime property descriptor)
- grinch.cgf.ui.AreaMarker — DECLARES_PROPERTY → grinch.cgf.ui.AreaMarker.reverseDisappearing (Runtime property descriptor)
- grinch.cgf.ui.AreaMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase (Runtime class __bases__)
- grinch.cgf.ui.CapturablePointEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.cgf.ui.ComponentBitMask — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- grinch.cgf.ui.ComponentProperty — DECLARES_METHOD → grinch.cgf.ui.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch.cgf.ui.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.ui.ComponentProperty.index (Runtime property descriptor)
- grinch.cgf.ui.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.ui.ComponentProperty.metadata (Runtime property descriptor)
- grinch.cgf.ui.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.ui.ComponentProperty.name (Runtime property descriptor)
- grinch.cgf.ui.ComponentProperty — DECLARES_PROPERTY → grinch.cgf.ui.ComponentProperty.ownerName (Runtime property descriptor)
- grinch.cgf.ui.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.DynamicAreaMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker (Runtime class __bases__)
- grinch.cgf.ui.DynamicMinimapMarkerComponent — DECLARES_METHOD → grinch.cgf.ui.DynamicMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- grinch.cgf.ui.DynamicMinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- grinch.cgf.ui.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.EventPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.GrinchCapturableMinimapMarker — DECLARES_METHOD → grinch.cgf.ui.GrinchCapturableMinimapMarker.onUpdated (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturableMinimapMarker — INHERITS → grinch.cgf.ui.GrinchMinimapMarker (Runtime class __bases__)
- grinch.cgf.ui.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.ui.GrinchCapturablePointComponent._onUpdateRequested (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.ui.GrinchCapturablePointComponent._sendEvent (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.ui.GrinchCapturablePointComponent.calculateEstTimeLeft (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.ui.GrinchCapturablePointComponent.calculatePercentage (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.ui.GrinchCapturablePointComponent.calculatePointsPerSecond (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.ui.GrinchCapturablePointComponent.onDestroy (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.ui.GrinchCapturablePointComponent.set_capturablePointOwnerTeam (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.ui.GrinchCapturablePointComponent.set_currentPoints (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.ui.GrinchCapturablePointComponent.set_invadersCount (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.ui.GrinchCapturablePointComponent.set_invadingTeam (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.ui.GrinchCapturablePointComponent.set_isContested (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.ui.GrinchCapturablePointComponent.set_ownershipState (Runtime class dictionary)
- grinch.cgf.ui.GrinchCapturablePointComponent — INHERITS → GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr (Runtime class __bases__)
- grinch.cgf.ui.GrinchCapturablePointComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- grinch.cgf.ui.GrinchDartStunMarker — INHERITS → grinch.cgf.ui._GrinchMarkerBase (Runtime class __bases__)
- grinch.cgf.ui.GrinchDeployMarker — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.GrinchHomebaseMarker — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.GrinchHudCapturablePointSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudCapturablePointSystem.update (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudCapturablePointSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.ui.GrinchHudDeployMarkerSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudDeployMarkerSystem._GrinchHudDeployMarkerSystem__sendDeployTimeLeft (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudDeployMarkerSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudDeployMarkerSystem.commonUpdate (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudDeployMarkerSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudDeployMarkerSystem.periodUpdate (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudDeployMarkerSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.ui.GrinchHudHomebaseMarkerSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudHomebaseMarkerSystem._GrinchHudHomebaseMarkerSystem__onAddedHomebaseMarker (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudHomebaseMarkerSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudHomebaseMarkerSystem.update (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudHomebaseMarkerSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.ui.GrinchHudMarkerSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudMarkerSystem._checkAndHide (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudMarkerSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudMarkerSystem._checkAndShow (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudMarkerSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudMarkerSystem.update (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudMarkerSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.ui.GrinchHudMinimapSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudMinimapSystem._GrinchHudMinimapSystem__detachCapturableMarker (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudMinimapSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudMinimapSystem.addMinimapMarker (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudMinimapSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudMinimapSystem.removeMinimapMarker (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudMinimapSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudMinimapSystem.update (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudMinimapSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.ui.GrinchHudRageUndeadMarkerSystem — DECLARES_METHOD → grinch.cgf.ui.GrinchHudRageUndeadMarkerSystem.update (Runtime class dictionary)
- grinch.cgf.ui.GrinchHudRageUndeadMarkerSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.ui.GrinchMinimapMarker — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.GrinchOwnershipState — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch.cgf.ui.GrinchRageUndeadMarker — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.GrinchSonarMarker — INHERITS → grinch.cgf.ui._GrinchMarkerBase (Runtime class __bases__)
- grinch.cgf.ui.HomebaseComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.HomebaseMarkerEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.ui.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.ui.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.ui.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.ui.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.ui.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.cgf.ui.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.ui.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.cgf.ui.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui.MinimapMarkerComponent — DECLARES_PROPERTY → grinch.cgf.ui.MinimapMarkerComponent.maskType (Runtime property descriptor)
- grinch.cgf.ui.MinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- grinch.cgf.ui.RageAbilityEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.cgf.ui.StaticAreaMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker (Runtime class __bases__)
- grinch.cgf.ui.StaticMinimapMarkerComponent — DECLARES_METHOD → grinch.cgf.ui.StaticMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- grinch.cgf.ui.StaticMinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- grinch.cgf.ui.TurretDeployEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.cgf.ui._GrinchMarkerBase — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.cgf.ui — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.cgf.ui — IMPORTS → CGF (Runtime module namespace reference)
- grinch.cgf.ui — IMPORTS → Math (Runtime module namespace reference)
- grinch.cgf.ui — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.cgf.ui — IMPORTS → logging (Runtime module namespace reference)
- grinch.cgf.ui — IMPORTS → math_utils (Runtime module namespace reference)
- grinch.cgf.ui — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:01Z | runtime_introspection | Read-only REPL inventory: 115 symbols and 116 relationships.
