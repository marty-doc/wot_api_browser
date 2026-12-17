# gui.battle_control.controllers.hit_direction_ctrl.components runtime API

- Module: gui.battle_control.controllers.hit_direction_ctrl.components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:19Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.hit_direction_ctrl.components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseHitComponent", 
    "DAMAGE_INDICATOR", 
    "GRAPHICS", 
    "HitDamageComponent", 
    "_VISUAL_DAMAGE_INDICATOR_SETTINGS", 
    "absolute_import", 
    "typing", 
    "weakref"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "invalidateSettings", 
    "pull", 
    "setUI", 
    "setVisible", 
    "ui"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/components.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.invalidateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/components.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.pull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent"
}

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.setUI

- Kind: method
- Signature: (self, ui, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ui", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/components.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/components.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.ui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent"
}

### gui.battle_control.controllers.hit_direction_ctrl.components.DAMAGE_INDICATOR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ANIMATION", 
    "DAMAGE_VALUE", 
    "DYNAMIC_INDICATOR", 
    "PRESET_ALLIES", 
    "PRESET_CRITS", 
    "TYPE", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.components.HitDamageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "invalidateSettings"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.components.HitDamageComponent.invalidateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.HitDamageComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/components.py", 
    "first_line": 63, 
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

- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.setUI (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.setVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.pull (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.ui (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.components.DAMAGE_INDICATOR — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.components.HitDamageComponent — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.components.HitDamageComponent.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.HitDamageComponent — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.components — IMPORTS → typing (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.components — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:19Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 16 relationships.
