# story_mode.gui.scaleform.daapi.view.battle.markers_components runtime API

- Module: story_mode.gui.scaleform.daapi.view.battle.markers_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:18Z
- Symbols: 138
- Resources: 0

## Runtime symbols

### story_mode.gui.scaleform.daapi.view.battle.markers_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "AbilityFullScreenMapComponent", 
    "AbilityLocationMarkerComponent", 
    "AbilityMinimapComponent", 
    "AbilityReconFullscreenMapComponent", 
    "AbilityReconMinimapComponent", 
    "BaseMinimapMarkerComponent", 
    "BigWorld", 
    "CIRCLE_STYLE", 
    "CONTAINER_NAME", 
    "ComponentBitMask", 
    "ENTRY_SYMBOL_NAME", 
    "IBattleSessionProvider", 
    "INVALID_TARGET_ID", 
    "LootFullScreenMapComponent", 
    "LootMarkerComponent", 
    "LootMinimapComponent", 
    "MarkerType", 
    "Math", 
    "PolygonalZoneFullScreenMapMarkerComponent", 
    "PolygonalZoneMinimapMarkerComponent", 
    "R", 
    "RECON_ABILITY", 
    "SMBitmapComponent", 
    "SMFullScreenMapBitmapComponent", 
    "SMPolygonalZoneMinimapMarkerComponent", 
    "SoundGroups", 
    "StoryModeLootableComponent", 
    "TYPE_CHECKING", 
    "VDAY_LOOT_CAPTURE_COMPLETE_SOUND", 
    "VDAY_LOOT_CAPTURE_PROGRESS_SOUND", 
    "VDAY_LOOT_CAPTURE_RTPC", 
    "VDAY_LOOT_CAPTURE_START_SOUND", 
    "VDAY_LOOT_CAPTURE_STOP_SOUND", 
    "VIEW_RANGE_CIRCLES_AS3_DESCR", 
    "WWISE", 
    "World2DLocationMarkerComponent", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "division", 
    "minimap_utils", 
    "round_py2_style", 
    "time_utils"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityFullScreenMapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityFullScreenMapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityFullScreenMapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityLocationMarkerComponent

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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityLocationMarkerComponent.bcMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityLocationMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent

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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MINIMAP_SIZE", 
    "_applyScale", 
    "maskType"
  ], 
  "bases": [
    "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent._applyScale

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_addRangeCircle", 
    "_applyScale", 
    "_createMarker", 
    "_deleteMarker", 
    "_removeRangeCircle", 
    "_sessionProvider"
  ], 
  "bases": [
    "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._addRangeCircle

- Kind: method
- Signature: (self, position, viewRangeRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "viewRangeRadius"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._applyScale

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._createMarker

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._deleteMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._removeRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent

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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._createMarker

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._deleteMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._getPlugin

- Kind: method
- Signature: (self, guiProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.attachGUI

- Kind: method
- Signature: (self, guiProvider, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.detachGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.setMarkerMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.CIRCLE_STYLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALPHA", 
    "COLOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.CONTAINER_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALIVE_VEHICLES", 
    "DEAD_VEHICLES", 
    "EQUIPMENTS", 
    "FLAGS", 
    "HQS", 
    "ICONS", 
    "PERSONAL", 
    "PROTECTION_ZONE", 
    "TEAM_POINTS", 
    "ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.ComponentBitMask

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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.ENTRY_SYMBOL_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ALLY_TEAM_BASE", 
    "ALLY_TEAM_SPAWN", 
    "ANIMATION", 
    "AOE_ARTILLERY_ENTRY", 
    "ARCADE_CAMERA", 
    "ARTILLERY_ENTRY", 
    "ARTILLERY_YELLOW_ENTRY", 
    "ARTY_HIT_DOT_MARKER", 
    "ARTY_MARKER", 
    "ATTENTION_MARKER", 
    "BOMBER_ENTRY", 
    "COMP7_RECON", 
    "CONTROL_POINT", 
    "DEAD_POINT", 
    "DISCOVERED_ITEM_MARKER", 
    "ENEMY_TEAM_BASE", 
    "ENEMY_TEAM_SPAWN", 
    "EPIC_DEPLOY_HQ_ALLY", 
    "EPIC_DEPLOY_HQ_ENEMY", 
    "EPIC_DEPLOY_SECTOR_BASE_ALLY", 
    "EPIC_DEPLOY_SECTOR_BASE_ENEMY", 
    "EPIC_FLP", 
    "EPIC_HQ", 
    "EPIC_HQ_ALLY", 
    "EPIC_HQ_ENEMY", 
    "EPIC_PROTECTION_ZONE", 
    "EPIC_REPAIR", 
    "EPIC_SECTOR", 
    "EPIC_SECTOR_ALLY_BASE", 
    "EPIC_SECTOR_ENEMY_BASE", 
    "EPIC_SECTOR_OVERLAY", 
    "FLAG_POINT_MARKER", 
    "LOCATION_MARKER", 
    "MARK_OBJECTIVE_ATK", 
    "MARK_OBJECTIVE_DEF", 
    "MARK_OBJECTIVE_REPLY_ATK", 
    "MARK_OBJECTIVE_REPLY_DEF", 
    "MARK_POSITION", 
    "NAVIGATION_POINT_MARKER", 
    "RADAR_ANIM", 
    "RECON_ENTRY", 
    "SHOOTING_POINT_MARKER", 
    "SIGHT_POINTER", 
    "SMOKE_ENTRY", 
    "STRATEGIC_CAMERA", 
    "UNSPOTTED_MARKER", 
    "VEHICLE", 
    "VIDEO_CAMERA", 
    "VIEW_POINT", 
    "VIEW_RANGE_CIRCLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider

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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.INVALID_TARGET_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootFullScreenMapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootFullScreenMapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootFullScreenMapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_cancelTimer", 
    "_onStartCapturing", 
    "_onStopCapturing", 
    "_setupMarker", 
    "_tick", 
    "bcMarkerType", 
    "clear", 
    "configReader"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._cancelTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._onStartCapturing

- Kind: method
- Signature: (self, startTime, captureTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startTime", 
      "captureTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._onStopCapturing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent.bcMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_setupMarker", 
    "configReader", 
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType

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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneFullScreenMapMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneFullScreenMapMarkerComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneFullScreenMapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent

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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__getMarkerProperties

- Kind: method
- Signature: (self, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__isColorBlind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._addMask

- Kind: method
- Signature: (self, guid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._fillMaskingPolygons

- Kind: method
- Signature: (self, mask, xc, yc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._getGradientSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._initPolygon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._updateMasks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._updatePolygon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.detachGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.getPolygon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.isVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.RECON_ABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_setupMarker", 
    "configReader", 
    "maskType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gui"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMFullScreenMapBitmapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "maskType"
  ], 
  "bases": [
    "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMFullScreenMapBitmapComponent.maskType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMFullScreenMapBitmapComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getSize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent._getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/markers_components.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PREFAB_URL_BY_STYLE", 
    "_loadPrefab", 
    "_onPrefabLoaded", 
    "onDestroy", 
    "set_startTime"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent._loadPrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/StoryModeLootableComponent.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent._onPrefabLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objects", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/StoryModeLootableComponent.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/StoryModeLootableComponent.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent.set_startTime

- Kind: method
- Signature: (self, prevValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/StoryModeLootableComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.VDAY_LOOT_CAPTURE_COMPLETE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.VDAY_LOOT_CAPTURE_PROGRESS_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.VDAY_LOOT_CAPTURE_RTPC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.VDAY_LOOT_CAPTURE_START_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.VDAY_LOOT_CAPTURE_STOP_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.VIEW_RANGE_CIRCLES_AS3_DESCR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AS_ADD_DYN_CIRCLE", 
    "AS_ADD_MAX_DRAW_CIRCLE", 
    "AS_ADD_MAX_VIEW_CIRCLE", 
    "AS_ADD_MIN_SPOTTING_CIRCLE", 
    "AS_DEL_DYN_CIRCLE", 
    "AS_DEL_MAX_DRAW_CIRCLE", 
    "AS_DEL_MAX_VIEW_CIRCLE", 
    "AS_DEL_MIN_SPOTTING_CIRCLE", 
    "AS_INIT_ARENA_SIZE", 
    "AS_REMOVE_ALL_CIRCLES", 
    "AS_UPDATE_DYN_CIRCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent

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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent._setupMarker

- Kind: method
- Signature: (self, gui, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.bcMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.configReader

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.guiMarkerType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.symbol

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent"
}

### story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.update

- Kind: method
- Signature: (self, distance, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent", 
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

### story_mode.gui.scaleform.daapi.view.battle.markers_components.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 41, 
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

- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityFullScreenMapComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityFullScreenMapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityFullScreenMapComponent — INHERITS → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityLocationMarkerComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityLocationMarkerComponent.bcMarkerType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityLocationMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent._applyScale (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconFullscreenMapComponent — INHERITS → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._addRangeCircle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._applyScale (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._createMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._deleteMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent._removeRangeCircle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityReconMinimapComponent — INHERITS → story_mode.gui.scaleform.daapi.view.battle.markers_components.AbilityMinimapComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._createMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._deleteMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._getPlugin (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.attachGUI (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.clear (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.configReader (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.detachGUI (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.setMarkerMatrix (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.setVisible (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.update (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.BaseMinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components._IMarkerComponentBase (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.CIRCLE_STYLE — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.CONTAINER_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.ComponentBitMask — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.ENTRY_SYMBOL_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.exit (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.getCtx (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.start (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.stop (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.battleCache (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.dynamic (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.invitations (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider.shared (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootFullScreenMapComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.LootFullScreenMapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootFullScreenMapComponent — INHERITS → story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._cancelTimer (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._onStartCapturing (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._onStopCapturing (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent._tick (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent.clear (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent.configReader (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent.bcMarkerType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DLocationMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent.configReader (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.LootMinimapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType.getEnumValueByName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneFullScreenMapMarkerComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneFullScreenMapMarkerComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneFullScreenMapMarkerComponent — INHERITS → story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__getMarkerProperties (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__isColorBlind (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._PolygonalZoneMinimapMarkerComponent__onSettingsChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._addMask (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._fillMaskingPolygons (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._getGradientSize (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._getSize (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._initPolygon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._updateMasks (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent._updatePolygon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.configReader (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.detachGUI (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.getPolygon (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.setVisible (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.update (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent.isVisible (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.PolygonalZoneMinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.MinimapMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent.configReader (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.BaseMinimapMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMFullScreenMapBitmapComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.SMFullScreenMapBitmapComponent.maskType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMFullScreenMapBitmapComponent — INHERITS → story_mode.gui.scaleform.daapi.view.battle.markers_components.SMBitmapComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent._getSize (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.SMPolygonalZoneMinimapMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.PolygonalZoneMinimapMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent._loadPrefab (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent._onPrefabLoaded (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent.onDestroy (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent.set_startTime (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.StoryModeLootableComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.VIEW_RANGE_CIRCLES_AS3_DESCR — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent._onSettingsChanged (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent._setupMarker (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.configReader (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.update (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.bcMarkerType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.guiMarkerType (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent — DECLARES_PROPERTY → story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent.symbol (Runtime property descriptor)
- story_mode.gui.scaleform.daapi.view.battle.markers_components.World2DLocationMarkerComponent — INHERITS → gui.Scaleform.daapi.view.battle.shared.component_marker.markers_components.World2DMarkerComponent (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.markers_components — IMPORTS → BigWorld (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components — IMPORTS → Math (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components — IMPORTS → SoundGroups (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components — IMPORTS → WWISE (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components — IMPORTS → gui.battle_control.minimap_utils (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle.markers_components — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:18Z | runtime_introspection | Read-only REPL inventory: 138 symbols and 136 relationships.
