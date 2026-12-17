# gui.shared.gui_items.marker_items runtime API

- Module: gui.shared.gui_items.marker_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:34Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.marker_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPONENT_MARKER_TYPE_NAMES", 
    "DEFAULT_MARKER", 
    "FLAG", 
    "MarkerBase", 
    "MarkerParamsFactory", 
    "Math", 
    "ResMgr", 
    "SoftException", 
    "_COMPONENT_MARKERS_CONFIG", 
    "absolute_import", 
    "copy", 
    "importClass", 
    "init"
  ]
}

### gui.shared.gui_items.marker_items.DEFAULT_MARKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.marker_items.FLAG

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

### gui.shared.gui_items.marker_items.MarkerBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "COMPONENT_CLASS", 
    "_MarkerBase__initComponents", 
    "_idGen", 
    "addComponent", 
    "attachGUI", 
    "blockChangVisibility", 
    "clear", 
    "components", 
    "detachGUI", 
    "getComponentByType", 
    "getMarkerPosition", 
    "hasFullscreenMap", 
    "hasMarker2D", 
    "hasMinimap", 
    "isEmpty", 
    "isVisible", 
    "markerID", 
    "mask", 
    "setEntity", 
    "setMatrix", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.marker_items.MarkerBase._MarkerBase__initComponents

- Kind: method
- Signature: (self, config, markerBitMask, entity, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "config", 
      "markerBitMask", 
      "entity", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.addComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.attachGUI

- Kind: method
- Signature: (self, guiProvider, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiProvider"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.blockChangVisibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

### gui.shared.gui_items.marker_items.MarkerBase.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

### gui.shared.gui_items.marker_items.MarkerBase.detachGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.getComponentByType

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.getMarkerPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.hasFullscreenMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.hasMarker2D

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.hasMinimap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

### gui.shared.gui_items.marker_items.MarkerBase.markerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

### gui.shared.gui_items.marker_items.MarkerBase.mask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase"
}

### gui.shared.gui_items.marker_items.MarkerBase.setEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.setMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.MarkerBase.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.marker_items.MarkerParamsFactory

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

### gui.shared.gui_items.marker_items.MarkerParamsFactory._readComponent

- Kind: method
- Signature: (cls, section, componentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerParamsFactory", 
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

### gui.shared.gui_items.marker_items.MarkerParamsFactory._readComponents

- Kind: method
- Signature: (cls, config, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerParamsFactory", 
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

### gui.shared.gui_items.marker_items.MarkerParamsFactory._readParams

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerParamsFactory", 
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

### gui.shared.gui_items.marker_items.MarkerParamsFactory.buildBitMask

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerParamsFactory", 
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

### gui.shared.gui_items.marker_items.MarkerParamsFactory.getMarkerParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerParamsFactory", 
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

### gui.shared.gui_items.marker_items.MarkerParamsFactory.readConfigs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.marker_items.MarkerParamsFactory", 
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

### gui.shared.gui_items.marker_items.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.shared.gui_items.marker_items._COMPONENT_MARKERS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.marker_items.importClass

- Kind: function
- Signature: (classPath, defaultMod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "classPath", 
      "defaultMod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.marker_items.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/marker_items.py", 
    "first_line": 102, 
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

- gui.shared.gui_items.marker_items.FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase._MarkerBase__initComponents (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.addComponent (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.attachGUI (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.clear (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.detachGUI (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.getComponentByType (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.getMarkerPosition (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.hasFullscreenMap (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.hasMarker2D (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.hasMinimap (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.isEmpty (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.setEntity (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.setMatrix (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.setVisible (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerBase.update (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_PROPERTY → gui.shared.gui_items.marker_items.MarkerBase.blockChangVisibility (Runtime property descriptor)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_PROPERTY → gui.shared.gui_items.marker_items.MarkerBase.components (Runtime property descriptor)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_PROPERTY → gui.shared.gui_items.marker_items.MarkerBase.isVisible (Runtime property descriptor)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_PROPERTY → gui.shared.gui_items.marker_items.MarkerBase.markerID (Runtime property descriptor)
- gui.shared.gui_items.marker_items.MarkerBase — DECLARES_PROPERTY → gui.shared.gui_items.marker_items.MarkerBase.mask (Runtime property descriptor)
- gui.shared.gui_items.marker_items.MarkerBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.marker_items.MarkerParamsFactory — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerParamsFactory._readComponent (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerParamsFactory — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerParamsFactory._readComponents (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerParamsFactory — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerParamsFactory._readParams (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerParamsFactory — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerParamsFactory.buildBitMask (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerParamsFactory — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerParamsFactory.getMarkerParams (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerParamsFactory — DECLARES_METHOD → gui.shared.gui_items.marker_items.MarkerParamsFactory.readConfigs (Runtime class dictionary)
- gui.shared.gui_items.marker_items.MarkerParamsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.marker_items.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.gui_items.marker_items — IMPORTS → Math (Runtime module namespace reference)
- gui.shared.gui_items.marker_items — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.shared.gui_items.marker_items — IMPORTS → copy (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:34Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 33 relationships.
