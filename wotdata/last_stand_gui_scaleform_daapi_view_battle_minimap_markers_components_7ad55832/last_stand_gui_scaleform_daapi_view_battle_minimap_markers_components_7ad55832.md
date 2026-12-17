# last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:54Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BotSpawnNotificationMarkerComponent", 
    "CampMinimapMarkerComponent", 
    "LSStaticDeathZoneMinimapMarkerComponent", 
    "MINIMAP_SCALE_TYPES", 
    "MagnusMinimapMarkerComponent", 
    "MarkerType", 
    "MinimapMarkerComponent", 
    "SoundGroups", 
    "StaticDeathZoneMinimapMarkerComponent", 
    "absolute_import", 
    "settings"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.BotSpawnNotificationMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ANIMATION_NAME", 
    "_GUI_PROPS_NAME", 
    "_setupMarker"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.BotSpawnNotificationMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.BotSpawnNotificationMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/markers_components.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createMarker", 
    "_setupMarker", 
    "bcMarkerType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent._createMarker

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/markers_components.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/markers_components.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent.bcMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MINIMAP_1M_IN_PX", 
    "_getSize", 
    "_setupMarker"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent._getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/markers_components.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/markers_components.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MINIMAP_SCALE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ADAPTED_SCALE", 
    "NATIVE", 
    "NO_SCALE", 
    "PROPORTIONAL", 
    "REAL_SCALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MagnusMinimapMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_setupMarker"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MagnusMinimapMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MagnusMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/minimap/markers_components.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType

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

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType", 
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

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MinimapMarkerComponent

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

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MinimapMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MinimapMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getPolygon", 
    "isVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent.getPolygon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.BotSpawnNotificationMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.BotSpawnNotificationMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.BotSpawnNotificationMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent._createMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent.bcMarkerType (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent._getSize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.LSStaticDeathZoneMinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MINIMAP_SCALE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MagnusMinimapMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MagnusMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MagnusMinimapMarkerComponent — INHERITS → last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.CampMinimapMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType.getEnumValueByName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MinimapMarkerComponent — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MinimapMarkerComponent.maskType (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.MinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent.getPolygon (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent.isVisible (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components.StaticDeathZoneMinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components — IMPORTS → SoundGroups (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.minimap.markers_components — IMPORTS → gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:54Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 21 relationships.
