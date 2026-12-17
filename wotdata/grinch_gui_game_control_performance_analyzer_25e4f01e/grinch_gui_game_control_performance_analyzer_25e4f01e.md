# grinch.gui.game_control.performance_analyzer runtime API

- Module: grinch.gui.game_control.performance_analyzer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:10Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### grinch.gui.game_control.performance_analyzer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_PERFORMANCE_GROUP_LIMITS", 
    "GRAPHICS", 
    "IPerformanceAnalyzer", 
    "ISettingsCore", 
    "LimitType", 
    "PerformanceAnalyzer", 
    "PerformanceGroup", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

### grinch.gui.game_control.performance_analyzer.GRAPHICS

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

### grinch.gui.game_control.performance_analyzer.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.GRAPHICS", 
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

### grinch.gui.game_control.performance_analyzer.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.GRAPHICS", 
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

### grinch.gui.game_control.performance_analyzer.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.GRAPHICS", 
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

### grinch.gui.game_control.performance_analyzer.IPerformanceAnalyzer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getPerformanceGroup"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.game_control.performance_analyzer.IPerformanceAnalyzer.getPerformanceGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.IPerformanceAnalyzer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupLimitMap", 
      "defaultGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "grinch/scripts/client/grinch/skeletons/performance_analyzer.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.game_control.performance_analyzer.ISettingsCore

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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

### grinch.gui.game_control.performance_analyzer.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

### grinch.gui.game_control.performance_analyzer.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

### grinch.gui.game_control.performance_analyzer.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

### grinch.gui.game_control.performance_analyzer.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore"
}

### grinch.gui.game_control.performance_analyzer.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.ISettingsCore", 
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

### grinch.gui.game_control.performance_analyzer.LimitType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HARDWARE_PARAMS", 
    "SYSTEM_DATA", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_PerformanceAnalyzer__analyzeClientSystem", 
    "_PerformanceAnalyzer__settingsCore", 
    "getPerformanceGroup"
  ], 
  "bases": [
    "grinch.skeletons.performance_analyzer.IPerformanceAnalyzer"
  ]
}

### grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer._PerformanceAnalyzer__analyzeClientSystem

- Kind: method
- Signature: (self, groupLimitMap, defaultGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupLimitMap", 
      "defaultGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/game_control/performance_analyzer.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer.getPerformanceGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupLimitMap", 
      "defaultGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "grinch/scripts/client/grinch/gui/game_control/performance_analyzer.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.game_control.performance_analyzer.PerformanceGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK", 
    "VERY_HIGH_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.game_control.performance_analyzer._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.game_control.performance_analyzer.GRAPHICS — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.GRAPHICS.getColorSettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.GRAPHICS — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.GRAPHICS — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.GRAPHICS.getScreenConstants (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.game_control.performance_analyzer.IPerformanceAnalyzer — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.IPerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.IPerformanceAnalyzer — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.applySetting (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.applySettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.applyStorages (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.clear (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.clearStorages (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.confirmChanges (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.fini (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.getApplyMethod (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.getSetting (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.init (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.isSettingChanged (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.packSettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.previewSetting (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.revertSettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_PROPERTY → grinch.gui.game_control.performance_analyzer.ISettingsCore.interfaceScale (Runtime property descriptor)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_PROPERTY → grinch.gui.game_control.performance_analyzer.ISettingsCore.isReady (Runtime property descriptor)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_PROPERTY → grinch.gui.game_control.performance_analyzer.ISettingsCore.options (Runtime property descriptor)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_PROPERTY → grinch.gui.game_control.performance_analyzer.ISettingsCore.serverSettings (Runtime property descriptor)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — DECLARES_PROPERTY → grinch.gui.game_control.performance_analyzer.ISettingsCore.storages (Runtime property descriptor)
- grinch.gui.game_control.performance_analyzer.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.performance_analyzer.LimitType — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer._PerformanceAnalyzer__analyzeClientSystem (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer — DECLARES_METHOD → grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- grinch.gui.game_control.performance_analyzer.PerformanceAnalyzer — INHERITS → grinch.skeletons.performance_analyzer.IPerformanceAnalyzer (Runtime class __bases__)
- grinch.gui.game_control.performance_analyzer.PerformanceGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.performance_analyzer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.game_control.performance_analyzer — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.gui.game_control.performance_analyzer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.game_control.performance_analyzer — IMPORTS → logging (Runtime module namespace reference)
- grinch.gui.game_control.performance_analyzer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:10Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 38 relationships.
