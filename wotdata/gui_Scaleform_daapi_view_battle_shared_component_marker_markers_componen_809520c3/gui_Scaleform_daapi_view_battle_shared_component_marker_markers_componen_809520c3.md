# gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:44Z
- Symbols: 186
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "AnimationSequence", 
    "AnimationSequenceMarkerComponent", 
    "BaseMinimapMarkerComponent", 
    "BattleCommStorageKeys", 
    "BigWorld", 
    "BitmaskHelper", 
    "Blending", 
    "COMPONENT_MARKER_TYPE_IDS", 
    "COMPONENT_MARKER_TYPE_NAMES", 
    "CombatSelectedArea", 
    "CommonMarkerType", 
    "ComponentBitMask", 
    "DirectionIndicatorMarkerComponent", 
    "FullscreenMapComponent", 
    "INVALID_TARGET_ID", 
    "ISettingsCore", 
    "LOG_CURRENT_EXCEPTION", 
    "MARKER_SYMBOL_NAME", 
    "MC_NAME", 
    "MarkerType", 
    "Math", 
    "MinimapMarkerComponent", 
    "PolygonalZoneMinimapMarkerComponent", 
    "R", 
    "ReplyStateForMarker", 
    "SWF", 
    "SequenceIDGenerator", 
    "StaticDeathZoneMinimapMarkerComponent", 
    "TerrainMarkerComponent", 
    "W2GTBattleZoneMinimapMarkerComponent", 
    "World2DActionMarkerComponent", 
    "World2DLocationMarkerComponent", 
    "World2DMarkerComponent", 
    "_IMarkerComponentBase", 
    "_getDirectionIndicator", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "division", 
    "indicators", 
    "logging", 
    "makeCallbackWeak", 
    "math", 
    "minimap_utils", 
    "old_div", 
    "settings_constants", 
    "typing", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent._AnimationSequenceMarkerComponent__onSequenceLoaded

- Kind: method
- Signature: (self, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._createMarker

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._deleteMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._getPlugin

- Kind: method
- Signature: (self, guiProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.attachGUI

- Kind: method
- Signature: (self, guiProvider, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.detachGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.setMarkerMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BattleCommStorageKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ENABLE_BATTLE_COMMUNICATION", 
    "ENABLE_COMMENDATIONS_FEEDBACK", 
    "SHOW_BASE_MARKERS", 
    "SHOW_CALLOUT_MESSAGES", 
    "SHOW_COM_IN_PLAYER_LIST", 
    "SHOW_LOCATION_MARKERS", 
    "SHOW_STICKY_MARKERS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.add

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.addIfNot

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.getSetBitIndexes

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.getSetBitsCount

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.hasAllBitsSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.hasAnyBitSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.isBitSet

- Kind: method
- Signature: (cls, number, bitIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "bitIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.iterateInt64SetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.iterateSetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.remove

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.removeIfHas

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.Blending

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ADD", 
    "MULTIPLY", 
    "NORMAL", 
    "SCREEN", 
    "SUBTRACT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.CommonMarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BASE", 
    "FRONTLINE_BASE", 
    "FRONTLINE_HEADQUARTER", 
    "FRONTLINE_WARNING", 
    "FRONTLINE_WAYPOINT", 
    "LOCATION", 
    "NORMAL", 
    "TARGET_POINT", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ComponentBitMask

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__currentShape

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__updateVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.attachGUI

- Kind: method
- Signature: (self, _, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.detachGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.update

- Kind: method
- Signature: (self, distance, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.FullscreenMapComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.FullscreenMapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.FullscreenMapComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.INVALID_TARGET_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MARKER_SYMBOL_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ATTENTION_MARKER", 
    "EQUIPMENT_MARKER", 
    "FLAG_MARKER", 
    "HEADQUARTER_TYPE", 
    "LOCATION_MARKER", 
    "NAVIGATION_MARKER", 
    "SAFE_ZONE_MARKER", 
    "SECTOR_BASE_TYPE", 
    "SECTOR_WARNING_MARKER", 
    "SHOOTING_MARKER", 
    "STATIC_ARTY_MARKER", 
    "STATIC_OBJECT_MARKER", 
    "STEP_REPAIR_MARKER_TYPE", 
    "TARGET_MARKER", 
    "TARGET_POINT_MARKER", 
    "UNSPOTTED_MARKER_HIT", 
    "VEHICLE_MARKER", 
    "WAYPOINT_MARKER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MC_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_PolygonalZoneMinimapMarkerComponent__getMarkerProperties", 
    "_PolygonalZoneMinimapMarkerComponent__isColorBlind", 
    "_PolygonalZoneMinimapMarkerComponent__onSettingsChanged", 
    "_addMask", 
    "_fillMaskingPolygons", 
    "_getGradientSize", 
    "_getSize", 
    "_initPolygon", 
    "_setupMarker", 
    "_updateMasks", 
    "_updatePolygon", 
    "configReader", 
    "detachGUI", 
    "getPolygon", 
    "isVisible", 
    "setVisible", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__getMarkerProperties

- Kind: method
- Signature: (self, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isColorBlind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__isColorBlind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._addMask

- Kind: method
- Signature: (self, guid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guid"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._fillMaskingPolygons

- Kind: method
- Signature: (self, mask, xc, yc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "mask", 
      "xc", 
      "yc"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._getGradientSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._initPolygon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._updateMasks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._updatePolygon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.detachGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.getPolygon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ReplyStateForMarker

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SWF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent.getPolygon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "Colors", 
    "DOT_GAP", 
    "DOT_RADIUS", 
    "FILL_ALPHA", 
    "FILL_COLOR", 
    "OUTLINE_ALPHA", 
    "OUTLINE_COLOR", 
    "OUTLINE_THICKNESS", 
    "OutlineStyle", 
    "ZoneState", 
    "_W2GTBattleZoneMinimapMarkerComponent__getMarkerProperties", 
    "_W2GTBattleZoneMinimapMarkerComponent__getState", 
    "_W2GTBattleZoneMinimapMarkerComponent__isColorBlind", 
    "_W2GTBattleZoneMinimapMarkerComponent__isPolygonValid", 
    "_W2GTBattleZoneMinimapMarkerComponent__onSettingsChanged", 
    "_W2GTBattleZoneMinimapMarkerComponent__setIcon", 
    "_W2GTBattleZoneMinimapMarkerComponent__updateColorsProperties", 
    "_W2GTBattleZoneMinimapMarkerComponent__updateState", 
    "_getSize", 
    "_initPolygon", 
    "_setupMarker", 
    "_setupPolygon", 
    "activeZone", 
    "bcMarkerType", 
    "changeVisibility", 
    "configReader", 
    "detachGUI", 
    "highlightZone", 
    "setVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__getMarkerProperties

- Kind: method
- Signature: (self, colorSection, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "colorSection", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__isColorBlind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__isPolygonValid

- Kind: method
- Signature: (self, polygon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "polygon"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__setIcon

- Kind: method
- Signature: (self, icon, iconX, iconY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "icon", 
      "iconX", 
      "iconY"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__updateColorsProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._initPolygon

- Kind: method
- Signature: (self, polygon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "polygon"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._setupMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "gui", 
      "polygon", 
      "zoneType", 
      "icon", 
      "iconX", 
      "iconY"
    ], 
    "code_flags": 24651, 
    "defaults": [
      "", 
      "", 
      "empty", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._setupPolygon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.activeZone

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.bcMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.changeVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.detachGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.highlightZone

- Kind: method
- Signature: (self, isHighlight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isHighlight"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent._deleteMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.bcMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.guiMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.symbol

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.bcMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.guiMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.symbol

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.update

- Kind: method
- Signature: (self, distance, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._createMarker

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._deleteMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.attachGUI

- Kind: method
- Signature: (self, guiProvider, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.detachGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.guiMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.setMarkerMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.symbol

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.update

- Kind: method
- Signature: (self, distance, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent", 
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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_idGen", 
    "attachGUI", 
    "bcMarkerType", 
    "clear", 
    "componentID", 
    "configReader", 
    "detachGUI", 
    "isVisible", 
    "maskType", 
    "position", 
    "positionWithOffset", 
    "setMarkerEntity", 
    "setMarkerMatrix", 
    "setMarkerPosition", 
    "setVisible", 
    "settingsCore", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.attachGUI

- Kind: method
- Signature: (self, guiProvider, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiProvider"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.bcMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.componentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.detachGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.positionWithOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase"
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setMarkerEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setMarkerMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "matrix"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setMarkerPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._getDirectionIndicator

- Kind: function
- Signature: (swf, mcName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "swf", 
      "mcName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/component_marker/markers_components.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._logger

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

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 85, 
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

- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent._AnimationSequenceMarkerComponent__onSequenceLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.AnimationSequenceMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._getPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BattleCommStorageKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BitmaskHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.Blending — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.CommonMarkerType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ComponentBitMask — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__updateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent._DirectionIndicatorMarkerComponent__currentShape (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.DirectionIndicatorMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.FullscreenMapComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.FullscreenMapComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.FullscreenMapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MARKER_SYMBOL_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__getMarkerProperties (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__isColorBlind (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._addMask (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._fillMaskingPolygons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._getGradientSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._getSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._initPolygon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._updateMasks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent._updatePolygon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.getPolygon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent.isVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.ReplyStateForMarker — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent.getPolygon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent.isVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.StaticDeathZoneMinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.TerrainMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__getMarkerProperties (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__isColorBlind (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__isPolygonValid (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__setIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__updateColorsProperties (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._W2GTBattleZoneMinimapMarkerComponent__updateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._getSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._initPolygon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent._setupPolygon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.activeZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.changeVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.highlightZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.W2GTBattleZoneMinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.guiMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent.symbol (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DActionMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.guiMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent.symbol (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._createMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._deleteMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent._setupMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.guiMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent.symbol (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.attachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.configReader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.detachGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setMarkerEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setMarkerMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setMarkerPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.bcMarkerType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.componentID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.isVisible (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.maskType (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.position (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase.positionWithOffset (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — IMPORTS → AnimationSequence (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — IMPORTS → CombatSelectedArea (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — IMPORTS → Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — IMPORTS → gui.Scaleform.daapi.view.battle.shared.indicators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — IMPORTS → gui.battle_control.minimap_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — IMPORTS → math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — IMPORTS → typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:44Z | runtime_introspection | Read-only REPL inventory: 186 symbols and 191 relationships.
