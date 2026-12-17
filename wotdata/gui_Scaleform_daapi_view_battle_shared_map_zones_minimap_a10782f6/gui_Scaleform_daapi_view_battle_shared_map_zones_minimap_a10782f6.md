# gui.Scaleform.daapi.view.battle.shared.map_zones.minimap runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.map_zones.minimap
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:04Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BATTLE_MINIMAP_CONSTS", 
    "MapZonesEntriesPlugin", 
    "MapZonesListener", 
    "MinimapLayerType", 
    "_layerTypesMapping", 
    "_logger", 
    "absolute_import", 
    "common", 
    "logging", 
    "settings", 
    "unicodeToStr", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.BATTLE_MINIMAP_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MODE_ATTENTION_TO", 
    "MODE_GOING_THERE", 
    "SCENARIO_EVENT_ALERT", 
    "SCENARIO_EVENT_EFFECT", 
    "SET_POINT_NUMBER", 
    "SET_STATE", 
    "STATE_ACTIVE", 
    "STATE_ATTACK", 
    "STATE_DEFAULT", 
    "STATE_IDLE", 
    "STATE_NOT_ACTIVE", 
    "STATE_REPLY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MINIMAP_ENTRY_SYMBOL", 
    "_MapZonesEntriesPlugin__addMarkerToZone", 
    "_MapZonesEntriesPlugin__addTransromedZone", 
    "_MapZonesEntriesPlugin__removeMarkerFromZone", 
    "_MapZonesEntriesPlugin__updateProgress", 
    "_onMarkerFromZoneRemoved", 
    "_onMarkerProgressUpdated", 
    "_onMarkerToZoneAdded", 
    "_onTransformedZoneRemoved", 
    "_onZoneTransformed", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin", 
    "gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__addMarkerToZone

- Kind: method
- Signature: (self, zoneMarker, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneMarker", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/minimap.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__addTransromedZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/minimap.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__removeMarkerFromZone

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/minimap.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__updateProgress

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/minimap.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onMarkerFromZoneRemoved

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/minimap.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onMarkerProgressUpdated

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneMarker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/minimap.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onMarkerToZoneAdded

- Kind: method
- Signature: (self, zoneMarker, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneMarker", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/minimap.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onTransformedZoneRemoved

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/minimap.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onZoneTransformed

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/minimap.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/minimap.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/minimap.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener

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

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onMarkerFromZoneRemoved

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener", 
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

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onMarkerProgressUpdated

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener", 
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

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onMarkerToZoneAdded

- Kind: method
- Signature: (self, zoneMarker, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener", 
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

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onTransformedZoneRemoved

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener", 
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

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onZoneTransformed

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener", 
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

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener.startListen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener", 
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

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener.stopListen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener", 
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

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MinimapLayerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALERT", 
    "ALL", 
    "BASE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap._logger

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

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.unicodeToStr

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.viewitems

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

### gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.viewvalues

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

- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.BATTLE_MINIMAP_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__addMarkerToZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__addTransromedZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__removeMarkerFromZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._MapZonesEntriesPlugin__updateProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onMarkerFromZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onMarkerProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onMarkerToZoneAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onTransformedZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin._onZoneTransformed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.map_zones.mixins.MapZonesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onMarkerFromZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onMarkerProgressUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onMarkerToZoneAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onTransformedZoneRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener._onZoneTransformed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener.startListen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener.stopListen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MapZonesListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap.MinimapLayerType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap — IMPORTS → gui.Scaleform.daapi.view.battle.shared.minimap.common (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap — IMPORTS → gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.map_zones.minimap — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:04Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 27 relationships.
