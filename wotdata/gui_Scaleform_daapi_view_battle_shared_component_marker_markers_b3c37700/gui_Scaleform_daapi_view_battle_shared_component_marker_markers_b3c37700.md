# gui.Scaleform.daapi.view.battle.shared.component_marker.markers runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.component_marker.markers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:44Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AnimationSequenceMarkerComponent", 
    "AreaMarker", 
    "ComponentBitMask", 
    "DirectionIndicatorMarkerComponent", 
    "FullscreenMapComponent", 
    "INVALID_TARGET_ID", 
    "MarkerBase", 
    "MinimapMarkerComponent", 
    "SequenceIDGenerator", 
    "TerrainMarkerComponent", 
    "World2DMarkerComponent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_AnimationSequenceMarkerComponent__onSequenceLoaded", 
    "clear", 
    "configReader", 
    "maskType", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent._AnimationSequenceMarkerComponent__onSequenceLoaded

- Kind: method
- Signature: (self, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceRefs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.areaRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.disappearingRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.getDistanceToArea

- Kind: method
- Signature: (self, observableVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.reverseDisappearing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.ComponentBitMask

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_DIRECT_INDICATOR_MC_NAME", 
    "_DIRECT_INDICATOR_SWF", 
    "_DirectionIndicatorMarkerComponent__currentShape", 
    "_DirectionIndicatorMarkerComponent__onSettingsChanged", 
    "_DirectionIndicatorMarkerComponent__updateVisibility", 
    "attachGUI", 
    "clear", 
    "configReader", 
    "detachGUI", 
    "maskType", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__currentShape

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__updateVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.attachGUI

- Kind: method
- Signature: (self, _, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.detachGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.update

- Kind: method
- Signature: (self, distance, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.FullscreenMapComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.FullscreenMapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.FullscreenMapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.INVALID_TARGET_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase._MarkerBase__initComponents

- Kind: method
- Signature: (self, config, markerBitMask, entity, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.addComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.attachGUI

- Kind: method
- Signature: (self, guiProvider, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.blockChangVisibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.detachGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.getComponentByType

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.getMarkerPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.hasFullscreenMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.hasMarker2D

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.hasMinimap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.markerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.mask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.setEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.setMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MinimapMarkerComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MinimapMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEF_COLOR", 
    "DEF_DIRECTION", 
    "DEF_SIZE", 
    "clear", 
    "configReader", 
    "maskType", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_METERS_STRING", 
    "_createMarker", 
    "_deleteMarker", 
    "_onSettingsChanged", 
    "_setupMarker", 
    "attachGUI", 
    "clear", 
    "configReader", 
    "detachGUI", 
    "guiMarkerType", 
    "maskType", 
    "setMarkerMatrix", 
    "setVisible", 
    "symbol", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._createMarker

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._deleteMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.attachGUI

- Kind: method
- Signature: (self, guiProvider, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiProvider"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.detachGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.guiMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.setMarkerMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "matrix"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.symbol

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.update

- Kind: method
- Signature: (self, distance, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers._logger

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers.viewvalues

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

- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent._AnimationSequenceMarkerComponent__onSequenceLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AnimationSequenceMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.getDistanceToArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.areaRadius (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.disappearingRadius (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker.reverseDisappearing (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.AreaMarker — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.ComponentBitMask — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__updateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__currentShape (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.DirectionIndicatorMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.FullscreenMapComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.FullscreenMapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.FullscreenMapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase._MarkerBase__initComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.addComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.getComponentByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.getMarkerPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.hasFullscreenMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.hasMarker2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.hasMinimap (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.isEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.setEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.setMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.blockChangVisibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.components (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.isVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.markerID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase.mask (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MarkerBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MinimapMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MinimapMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.MinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.TerrainMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.guiMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent.symbol (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers.World2DMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:44Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 78 relationships.
