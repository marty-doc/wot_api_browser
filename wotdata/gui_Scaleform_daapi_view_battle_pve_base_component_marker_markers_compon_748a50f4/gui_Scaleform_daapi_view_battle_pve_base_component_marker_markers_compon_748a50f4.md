# gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components runtime API

- Module: gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:40Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BaseMinimapMarkerComponent", 
    "ComponentBitMask", 
    "MarkerType", 
    "PveAnimatedFlagMarkerComponent", 
    "PveAttackDirectionComponent", 
    "PveAttackDirectionFullscreenMapComponent", 
    "PveAttackDirectionMinimapComponent", 
    "PveFlagFullscreenMapComponent", 
    "PveFlagLocationMarkerComponent", 
    "PveFlagMinimapComponent", 
    "PveFlagVehicleMarkerComponent", 
    "PveTargetFlagFullscreenMapComponent", 
    "PveTargetFlagMinimapComponent", 
    "ResMgr", 
    "World2DActionMarkerComponent", 
    "World2DLocationMarkerComponent", 
    "absolute_import", 
    "getIntegralFormat"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_createMarker", 
    "_deleteMarker", 
    "_getPlugin", 
    "_setupMarker", 
    "attachGUI", 
    "clear", 
    "configReader", 
    "detachGUI", 
    "maskType", 
    "setMarkerMatrix", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._createMarker

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._deleteMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._getPlugin

- Kind: method
- Signature: (self, guiProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiProvider"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.attachGUI

- Kind: method
- Signature: (self, guiProvider, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiProvider"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.detachGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.setMarkerMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "matrix"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.ComponentBitMask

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

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType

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

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType", 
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

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAnimatedFlagMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "bcMarkerType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAnimatedFlagMarkerComponent.bcMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAnimatedFlagMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_setupMarker", 
    "configReader"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionFullscreenMapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionFullscreenMapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionFullscreenMapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionMinimapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionMinimapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_setupMarker", 
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_setupMarker", 
    "bcMarkerType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent.bcMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_setupMarker", 
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_deleteMarker", 
    "_getVehicleMarker", 
    "_insertSymbol", 
    "_removeSymbol", 
    "_setupMarker", 
    "_updateDistance", 
    "attachGUI", 
    "clear", 
    "configReader", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._deleteMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._getVehicleMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._insertSymbol

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._removeSymbol

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._updateDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.attachGUI

- Kind: method
- Signature: (self, guiProvider, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiProvider"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.update

- Kind: method
- Signature: (self, distance, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/pve_base/component_marker/markers_components.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagFullscreenMapComponent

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

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagFullscreenMapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagFullscreenMapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagMinimapComponent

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

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagMinimapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagMinimapComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent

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

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent._deleteMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.bcMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.guiMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.symbol

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BOOST_START", 
    "BOUNDS", 
    "BOUNDS_MIN_SCALE", 
    "CULL_DISTANCE", 
    "DISTANCE_FOR_MIN_Y_OFFSET", 
    "INNER_BOUNDS", 
    "MAX_Y_BOOST", 
    "MAX_Y_OFFSET", 
    "MIN_SCALE", 
    "MIN_Y_OFFSET", 
    "_onSettingsChanged", 
    "_setupMarker", 
    "bcMarkerType", 
    "configReader", 
    "guiMarkerType", 
    "symbol", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.bcMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.guiMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.symbol

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.update

- Kind: method
- Signature: (self, distance, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.getIntegralFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_system_locale.py", 
    "first_line": 6, 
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

- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.BaseMinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.ComponentBitMask — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAnimatedFlagMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAnimatedFlagMarkerComponent.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAnimatedFlagMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionFullscreenMapComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionFullscreenMapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionFullscreenMapComponent — INHERITS → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionMinimapComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionMinimapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionMinimapComponent — INHERITS → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveAttackDirectionComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagFullscreenMapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagLocationMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagMinimapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._getVehicleMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._insertSymbol (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._removeSymbol (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent._updateDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveFlagVehicleMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagFullscreenMapComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagFullscreenMapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagFullscreenMapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagMinimapComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagMinimapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.PveTargetFlagMinimapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.guiMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent.symbol (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DActionMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.guiMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent.symbol (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components.World2DLocationMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.pve_base.component_marker.markers_components — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:40Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 66 relationships.
