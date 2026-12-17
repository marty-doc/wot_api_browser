# gui.Scaleform.daapi.view.battle.shared.markers2d.markers runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.markers2d.markers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:06Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AreaMarker", 
    "BaseMarker", 
    "Enum", 
    "Event", 
    "GUI", 
    "HIDDEN_VEHICLE_OFFSET", 
    "INVALID_TARGET_ID", 
    "LocationMarker", 
    "Marker", 
    "MarkerType", 
    "Math", 
    "ReplyStateForMarker", 
    "TankNodeNames", 
    "VehicleMarker", 
    "VehicleTargetMarker", 
    "absolute_import", 
    "getLocalAimPoint"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker.getBCMarkerType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker.getTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getActiveCommandID", 
    "getBoundCheckEnabled", 
    "getOwningTeam", 
    "setActiveCommandID", 
    "setBoundCheckEnabled", 
    "setOwningTeam"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.getActiveCommandID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.getBoundCheckEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.getOwningTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.setActiveCommandID

- Kind: method
- Signature: (self, commandID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "commandID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.setBoundCheckEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.setOwningTeam

- Kind: method
- Signature: (self, owningTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "owningTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.INVALID_TARGET_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMarkerSubtype", 
    "getPosition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker.getMarkerSubtype

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker.getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "destroy", 
    "getActiveCommandID", 
    "getIsReplied", 
    "getIsRepliedByPlayer", 
    "getIsSticky", 
    "getMarkerID", 
    "getReplyCount", 
    "getState", 
    "isActive", 
    "setActive", 
    "setIsReplied", 
    "setIsRepliedByPlayer", 
    "setIsSticky", 
    "setReplyCount", 
    "setState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getActiveCommandID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getIsReplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getIsRepliedByPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getIsSticky

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getMarkerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getReplyCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setActive

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setIsReplied

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setIsRepliedByPlayer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setIsSticky

- Kind: method
- Signature: (self, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setReplyCount

- Kind: method
- Signature: (self, replyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "replyCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType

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

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType", 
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

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.ReplyStateForMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATE_STATE", 
    "NO_ACTION", 
    "REPLIED_ALLY_STATE", 
    "REPLIED_ME_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.TankNodeNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleMarker__onModelChanged", 
    "_calculateGuiOffset", 
    "attach", 
    "destroy", 
    "detach", 
    "fetchMatrixProvider", 
    "getActionState", 
    "getHealth", 
    "getIsActionMarkerActive", 
    "getIsPlayerTeam", 
    "getMatrixProvider", 
    "getVehicleEntity", 
    "getVehicleID", 
    "isAlive", 
    "isSpeaking", 
    "setActionState", 
    "setIsActionMarkerActive", 
    "setSpeaking"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker._VehicleMarker__onModelChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker._calculateGuiOffset

- Kind: method
- Signature: (cls, vProxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vProxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.attach

- Kind: method
- Signature: (self, vProxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vProxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.fetchMatrixProvider

- Kind: method
- Signature: (cls, vProxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vProxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getActionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getIsActionMarkerActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getIsPlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getMatrixProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.isSpeaking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.setActionState

- Kind: method
- Signature: (self, actionState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.setIsActionMarkerActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.setSpeaking

- Kind: method
- Signature: (self, speaking)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speaking"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleTargetMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "fetchMatrixProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleTargetMarker.fetchMatrixProvider

- Kind: method
- Signature: (cls, vProxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleTargetMarker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vProxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/markers2d/markers.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.markers2d.markers.getLocalAimPoint

- Kind: function
- Signature: (vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/gun_rotation_shared.py", 
    "first_line": 94, 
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

- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker.getBCMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker.getTargetID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.AreaMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.getActiveCommandID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.getBoundCheckEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.getOwningTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.setActiveCommandID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.setBoundCheckEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker.setOwningTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.BaseMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum._convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker.getMarkerSubtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker.getPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.LocationMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getActiveCommandID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getIsReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getIsRepliedByPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getIsSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getMarkerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getReplyCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setIsReplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setIsRepliedByPlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setIsSticky (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setReplyCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.ReplyStateForMarker — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker._VehicleMarker__onModelChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker._calculateGuiOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.attach (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.detach (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.fetchMatrixProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getActionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getIsActionMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getIsPlayerTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getMatrixProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.getVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.isAlive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.isSpeaking (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.setActionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.setIsActionMarkerActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker.setSpeaking (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.Marker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleTargetMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleTargetMarker.fetchMatrixProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleTargetMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.markers.VehicleMarker (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers — IMPORTS → Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers — IMPORTS → GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.markers2d.markers — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:06Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 59 relationships.
