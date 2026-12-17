# AttackArtilleryFort runtime API

- Module: AttackArtilleryFort
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:37Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### AttackArtilleryFort

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AreaOfEffect", 
    "AttackArtilleryFort", 
    "BigWorld", 
    "GRAPHICS", 
    "ISettingsCore", 
    "Math", 
    "absolute_import", 
    "dependency"
  ]
}

### AttackArtilleryFort.AreaOfEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "MAX_LAG", 
    "_AreaOfEffect__destroyAreaGO", 
    "_AreaOfEffect__onAreaGOLoaded", 
    "_AreaOfEffect__onSettingsChanged", 
    "_AreaOfEffect__settingsCore", 
    "_adjustedDelay", 
    "_areaDestroy", 
    "_direction", 
    "_isAreaVisible", 
    "_isAttackerEnemy", 
    "_isMarkersManagerReady", 
    "_onMarkersCreated", 
    "_showArea", 
    "_showMarker", 
    "areaColor", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "sessionProvider"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "AreaOfEffect.EffectRunner"
  ]
}

### AttackArtilleryFort.AreaOfEffect._AreaOfEffect__destroyAreaGO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AttackArtilleryFort.AreaOfEffect._AreaOfEffect__onAreaGOLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.AreaOfEffect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objects", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AttackArtilleryFort.AreaOfEffect._AreaOfEffect__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.AreaOfEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AttackArtilleryFort.AreaOfEffect._adjustedDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

### AttackArtilleryFort.AreaOfEffect._areaDestroy

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.AreaOfEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AttackArtilleryFort.AreaOfEffect._direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

### AttackArtilleryFort.AreaOfEffect._isAreaVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AttackArtilleryFort.AreaOfEffect._isAttackerEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AttackArtilleryFort.AreaOfEffect._isMarkersManagerReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

### AttackArtilleryFort.AreaOfEffect._onMarkersCreated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.AreaOfEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AttackArtilleryFort.AreaOfEffect._showArea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AttackArtilleryFort.AreaOfEffect._showMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AttackArtilleryFort.AreaOfEffect.areaColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.AreaOfEffect"
}

### AttackArtilleryFort.AreaOfEffect.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.AreaOfEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AttackArtilleryFort.AreaOfEffect.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.AreaOfEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AttackArtilleryFort.AttackArtilleryFort

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_AttackArtilleryFort__settingsCore", 
    "_direction", 
    "_showMarker", 
    "areaColor"
  ], 
  "bases": [
    "AreaOfEffect.AreaOfEffect"
  ]
}

### AttackArtilleryFort.AttackArtilleryFort._direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.AttackArtilleryFort"
}

### AttackArtilleryFort.AttackArtilleryFort._showMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.AttackArtilleryFort", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AttackArtilleryFort.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AttackArtilleryFort.AttackArtilleryFort.areaColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.AttackArtilleryFort"
}

### AttackArtilleryFort.GRAPHICS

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

### AttackArtilleryFort.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.GRAPHICS", 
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

### AttackArtilleryFort.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.GRAPHICS", 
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

### AttackArtilleryFort.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.GRAPHICS", 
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

### AttackArtilleryFort.ISettingsCore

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

### AttackArtilleryFort.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

### AttackArtilleryFort.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

### AttackArtilleryFort.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

### AttackArtilleryFort.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

### AttackArtilleryFort.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

### AttackArtilleryFort.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AttackArtilleryFort.ISettingsCore"
}

### AttackArtilleryFort.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AttackArtilleryFort.ISettingsCore", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AttackArtilleryFort.AreaOfEffect — DECLARES_METHOD → AttackArtilleryFort.AreaOfEffect._AreaOfEffect__destroyAreaGO (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect — DECLARES_METHOD → AttackArtilleryFort.AreaOfEffect._AreaOfEffect__onAreaGOLoaded (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect — DECLARES_METHOD → AttackArtilleryFort.AreaOfEffect._AreaOfEffect__onSettingsChanged (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect — DECLARES_METHOD → AttackArtilleryFort.AreaOfEffect._areaDestroy (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect — DECLARES_METHOD → AttackArtilleryFort.AreaOfEffect._isAreaVisible (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect — DECLARES_METHOD → AttackArtilleryFort.AreaOfEffect._isAttackerEnemy (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect — DECLARES_METHOD → AttackArtilleryFort.AreaOfEffect._onMarkersCreated (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect — DECLARES_METHOD → AttackArtilleryFort.AreaOfEffect._showArea (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect — DECLARES_METHOD → AttackArtilleryFort.AreaOfEffect._showMarker (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect — DECLARES_METHOD → AttackArtilleryFort.AreaOfEffect.onEnterWorld (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect — DECLARES_METHOD → AttackArtilleryFort.AreaOfEffect.onLeaveWorld (Runtime class dictionary)
- AttackArtilleryFort.AreaOfEffect — DECLARES_PROPERTY → AttackArtilleryFort.AreaOfEffect._adjustedDelay (Runtime property descriptor)
- AttackArtilleryFort.AreaOfEffect — DECLARES_PROPERTY → AttackArtilleryFort.AreaOfEffect._direction (Runtime property descriptor)
- AttackArtilleryFort.AreaOfEffect — DECLARES_PROPERTY → AttackArtilleryFort.AreaOfEffect._isMarkersManagerReady (Runtime property descriptor)
- AttackArtilleryFort.AreaOfEffect — DECLARES_PROPERTY → AttackArtilleryFort.AreaOfEffect.areaColor (Runtime property descriptor)
- AttackArtilleryFort.AreaOfEffect — INHERITS → AreaOfEffect.EffectRunner (Runtime class __bases__)
- AttackArtilleryFort.AreaOfEffect — INHERITS → BigWorld.Entity (Runtime class __bases__)
- AttackArtilleryFort.AttackArtilleryFort — DECLARES_METHOD → AttackArtilleryFort.AttackArtilleryFort._showMarker (Runtime class dictionary)
- AttackArtilleryFort.AttackArtilleryFort — DECLARES_PROPERTY → AttackArtilleryFort.AttackArtilleryFort._direction (Runtime property descriptor)
- AttackArtilleryFort.AttackArtilleryFort — DECLARES_PROPERTY → AttackArtilleryFort.AttackArtilleryFort.areaColor (Runtime property descriptor)
- AttackArtilleryFort.AttackArtilleryFort — INHERITS → AreaOfEffect.AreaOfEffect (Runtime class __bases__)
- AttackArtilleryFort.GRAPHICS — DECLARES_METHOD → AttackArtilleryFort.GRAPHICS.getColorSettings (Runtime class dictionary)
- AttackArtilleryFort.GRAPHICS — DECLARES_METHOD → AttackArtilleryFort.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- AttackArtilleryFort.GRAPHICS — DECLARES_METHOD → AttackArtilleryFort.GRAPHICS.getScreenConstants (Runtime class dictionary)
- AttackArtilleryFort.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.applySetting (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.applySettings (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.applyStorages (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.clear (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.clearStorages (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.confirmChanges (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.fini (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.getSetting (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.init (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.packSettings (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.previewSetting (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.revertSettings (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_METHOD → AttackArtilleryFort.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AttackArtilleryFort.ISettingsCore — DECLARES_PROPERTY → AttackArtilleryFort.ISettingsCore.interfaceScale (Runtime property descriptor)
- AttackArtilleryFort.ISettingsCore — DECLARES_PROPERTY → AttackArtilleryFort.ISettingsCore.isReady (Runtime property descriptor)
- AttackArtilleryFort.ISettingsCore — DECLARES_PROPERTY → AttackArtilleryFort.ISettingsCore.options (Runtime property descriptor)
- AttackArtilleryFort.ISettingsCore — DECLARES_PROPERTY → AttackArtilleryFort.ISettingsCore.serverSettings (Runtime property descriptor)
- AttackArtilleryFort.ISettingsCore — DECLARES_PROPERTY → AttackArtilleryFort.ISettingsCore.storages (Runtime property descriptor)
- AttackArtilleryFort.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- AttackArtilleryFort — IMPORTS → BigWorld (Runtime module namespace reference)
- AttackArtilleryFort — IMPORTS → Math (Runtime module namespace reference)
- AttackArtilleryFort — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:37Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 50 relationships.
