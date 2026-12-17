# gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:03Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MapZonesListener", 
    "MapZonesPlugin", 
    "Math", 
    "_MS_MARKER_BOUNDS", 
    "_MS_MARKER_BOUNDS_MIN_SCALE", 
    "_MS_MARKER_CULL_DISTANCE", 
    "_MS_MARKER_INNER_BOUNDS", 
    "_MS_MARKER_MIN_SCALE", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "plugins", 
    "typing", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onMarkerFromZoneRemoved", 
    "_onMarkerProgressUpdated", 
    "_onMarkerToZoneAdded", 
    "_onTransformedZoneRemoved", 
    "_onZoneTransformed", 
    "_sessionProvider", 
    "startListen", 
    "stopListen"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onMarkerFromZoneRemoved

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/mixins.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onMarkerProgressUpdated

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/mixins.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onMarkerToZoneAdded

- Kind: method
- Signature: (self, zoneMarker, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneMarker", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/mixins.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onTransformedZoneRemoved

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/mixins.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onZoneTransformed

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/mixins.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener.startListen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/mixins.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener.stopListen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/mixins.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MINIMAP_ENTRY_SYMBOL", 
    "_MapZonesPlugin__addMarkerToZone", 
    "_MapZonesPlugin__destroyMarkers", 
    "_MapZonesPlugin__removeMarkerFromZone", 
    "_MapZonesPlugin__updateProgress", 
    "_onMarkerFromZoneRemoved", 
    "_onMarkerProgressUpdated", 
    "_onMarkerToZoneAdded", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__addMarkerToZone

- Kind: method
- Signature: (self, zoneMarker, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneMarker", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/markers2d.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__destroyMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/markers2d.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__removeMarkerFromZone

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/markers2d.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__updateProgress

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/markers2d.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._onMarkerFromZoneRemoved

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/markers2d.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._onMarkerProgressUpdated

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/markers2d.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._onMarkerToZoneAdded

- Kind: method
- Signature: (self, zoneMarker, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneMarker", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/markers2d.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/markers2d.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/markers2d.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d._MS_MARKER_CULL_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d._MS_MARKER_MIN_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d._logger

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

### gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.viewvalues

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

- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onMarkerFromZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onMarkerProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onMarkerToZoneAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onTransformedZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener._onZoneTransformed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener.startListen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener.stopListen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__addMarkerToZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__destroyMarkers (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__removeMarkerFromZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._MapZonesPlugin__updateProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._onMarkerFromZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._onMarkerProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin._onMarkerToZoneAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d.MapZonesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins.MarkerPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d — IMPORTS → Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d — IMPORTS → gui.Scaleform.daapi.view.battle.shared.markers2d.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.map_zones.markers2d — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:03Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 24 relationships.
