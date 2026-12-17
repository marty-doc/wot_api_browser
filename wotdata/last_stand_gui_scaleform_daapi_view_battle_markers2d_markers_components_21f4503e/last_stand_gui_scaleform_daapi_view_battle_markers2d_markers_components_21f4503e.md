# last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:49Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Camp2DActionMarkerComponent", 
    "DefaultMarkerSubType", 
    "Magnus2DActionMarkerComponent", 
    "World2DActionMarkerComponent", 
    "absolute_import"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_deleteMarker", 
    "_setupMarker", 
    "_updateSticky"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent._deleteMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/markers_components.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/markers_components.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent._updateSticky

- Kind: method
- Signature: (self, componentID, isSticky)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "isSticky"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/markers_components.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.DefaultMarkerSubType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALLY_MARKER_SUBTYPE", 
    "ENEMY_MARKER_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_deleteMarker", 
    "_setupMarker", 
    "configReader"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent._deleteMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/markers_components.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/markers_components.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/markers2d/markers_components.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MARKER_BOUNDS", 
    "MARKER_BOUND_MIN_SCALE", 
    "MARKER_CULL_DISTANCE", 
    "MARKER_INNER_BOUNDS", 
    "MARKER_MIN_SCALE", 
    "_deleteMarker", 
    "_onSettingsChanged", 
    "_setupMarker", 
    "bcMarkerType", 
    "configReader", 
    "guiMarkerType", 
    "symbol"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent._deleteMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.bcMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.guiMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.symbol

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent._deleteMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent._updateSticky (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Camp2DActionMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.DefaultMarkerSubType — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent._deleteMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent.configReader (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.Magnus2DActionMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent._deleteMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent._onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent._setupMarker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.configReader (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.bcMarkerType (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.guiMarkerType (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent.symbol (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.markers2d.markers_components.World2DActionMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:49Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.
