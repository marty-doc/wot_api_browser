# SectorBase runtime API

- Module: SectorBase
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:07Z
- Symbols: 165
- Resources: 0

## Runtime symbols

### SectorBase

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "ENVIRONMENT_EFFECTS_CONFIG_FILE", 
    "FlagModel", 
    "FlagSettings", 
    "GRAPHICS", 
    "ISettingsCore", 
    "Matrix", 
    "ResMgr", 
    "SectorBase", 
    "SoundGroups", 
    "Vector2", 
    "Vector3", 
    "Vector4", 
    "_SectorBaseSettingsCache", 
    "_g_sectorBaseSettings", 
    "absolute_import", 
    "dependency", 
    "division"
  ]
}

### SectorBase.ENVIRONMENT_EFFECTS_CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### SectorBase.FlagModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "changeFlagColor", 
    "model", 
    "setupFlag", 
    "startFlagAnimation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SectorBase.FlagModel.changeFlagColor

- Kind: method
- Signature: (self, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.FlagModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlagModel.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.FlagModel.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagModel"
}

### SectorBase.FlagModel.setupFlag

- Kind: method
- Signature: (self, position, flagSettings, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.FlagModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "flagSettings", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlagModel.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.FlagModel.startFlagAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.FlagModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlagModel.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.FlagSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

FlagSettings(flagCompounModel, flagAlias, flagAnim, flagBackgroundTex, flagEmblemTex, flagEmblemTexCoords, spaceID)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "flagAlias", 
    "flagAnim", 
    "flagBackgroundTex", 
    "flagCompounModel", 
    "flagEmblemTex", 
    "flagEmblemTexCoords", 
    "spaceID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### SectorBase.FlagSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.FlagSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.FlagSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FlagSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "SectorBase.FlagSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.FlagSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FlagSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "SectorBase.FlagSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### SectorBase.FlagSettings.flagAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

### SectorBase.FlagSettings.flagAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

### SectorBase.FlagSettings.flagBackgroundTex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

### SectorBase.FlagSettings.flagCompounModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

### SectorBase.FlagSettings.flagEmblemTex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

### SectorBase.FlagSettings.flagEmblemTexCoords

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

### SectorBase.FlagSettings.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.FlagSettings"
}

### SectorBase.GRAPHICS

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

### SectorBase.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.GRAPHICS", 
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

### SectorBase.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.GRAPHICS", 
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

### SectorBase.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.GRAPHICS", 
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

### SectorBase.ISettingsCore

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

### SectorBase.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.ISettingsCore"
}

### SectorBase.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.ISettingsCore"
}

### SectorBase.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.ISettingsCore"
}

### SectorBase.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.ISettingsCore"
}

### SectorBase.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.ISettingsCore"
}

### SectorBase.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.ISettingsCore", 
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

### SectorBase.Matrix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### SectorBase.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "SectorBase.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Matrix"
}

### SectorBase.SectorBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_OVER_TERRAIN_HEIGHT", 
    "_PLAYER_TEAM_PARAMS", 
    "_SectorBase__getTeamParams", 
    "_SectorBase__settingsCore", 
    "active", 
    "isPlayerTeam", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites", 
    "set_capturingStopped", 
    "set_expectedCaptureTime", 
    "set_invadersCount", 
    "set_isActive", 
    "set_isCaptured", 
    "set_pointsPercentage"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### SectorBase.SectorBase._SectorBase__getTeamParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.SectorBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/SectorBase.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.SectorBase.active

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.SectorBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/SectorBase.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.SectorBase.isPlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.SectorBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/SectorBase.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.SectorBase.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.SectorBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/SectorBase.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.SectorBase.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.SectorBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/SectorBase.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.SectorBase.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.SectorBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/SectorBase.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.SectorBase.set_capturingStopped

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.SectorBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/SectorBase.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.SectorBase.set_expectedCaptureTime

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.SectorBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/SectorBase.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.SectorBase.set_invadersCount

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.SectorBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/SectorBase.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.SectorBase.set_isActive

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.SectorBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/SectorBase.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.SectorBase.set_isCaptured

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.SectorBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/SectorBase.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.SectorBase.set_pointsPercentage

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase.SectorBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/SectorBase.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### SectorBase.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector2"
}

### SectorBase.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### SectorBase.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector3"
}

### SectorBase.Vector4

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "tuple", 
    "w", 
    "x", 
    "y", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### SectorBase.Vector4.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector4) -> Vector4


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector4) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector4) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector4) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector4) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector4) -> None


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector4, arg0: float) -> Vector4\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector4, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector4, arg0: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector4, arg0: Vector4) -> bool\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "SectorBase.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector4) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### SectorBase.Vector4.w

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase.Vector4.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "SectorBase.Vector4"
}

### SectorBase._SectorBaseSettingsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "initSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SectorBase._SectorBaseSettingsCache.initSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SectorBase._SectorBaseSettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/SectorBase.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SectorBase._g_sectorBaseSettings

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- SectorBase.FlagModel — DECLARES_METHOD → SectorBase.FlagModel.changeFlagColor (Runtime class dictionary)
- SectorBase.FlagModel — DECLARES_METHOD → SectorBase.FlagModel.setupFlag (Runtime class dictionary)
- SectorBase.FlagModel — DECLARES_METHOD → SectorBase.FlagModel.startFlagAnimation (Runtime class dictionary)
- SectorBase.FlagModel — DECLARES_PROPERTY → SectorBase.FlagModel.model (Runtime property descriptor)
- SectorBase.FlagModel — INHERITS → __builtin__.object (Runtime class __bases__)
- SectorBase.FlagSettings — DECLARES_METHOD → SectorBase.FlagSettings._asdict (Runtime class dictionary)
- SectorBase.FlagSettings — DECLARES_METHOD → SectorBase.FlagSettings._make (Runtime class dictionary)
- SectorBase.FlagSettings — DECLARES_METHOD → SectorBase.FlagSettings._replace (Runtime class dictionary)
- SectorBase.FlagSettings — DECLARES_PROPERTY → SectorBase.FlagSettings.flagAlias (Runtime property descriptor)
- SectorBase.FlagSettings — DECLARES_PROPERTY → SectorBase.FlagSettings.flagAnim (Runtime property descriptor)
- SectorBase.FlagSettings — DECLARES_PROPERTY → SectorBase.FlagSettings.flagBackgroundTex (Runtime property descriptor)
- SectorBase.FlagSettings — DECLARES_PROPERTY → SectorBase.FlagSettings.flagCompounModel (Runtime property descriptor)
- SectorBase.FlagSettings — DECLARES_PROPERTY → SectorBase.FlagSettings.flagEmblemTex (Runtime property descriptor)
- SectorBase.FlagSettings — DECLARES_PROPERTY → SectorBase.FlagSettings.flagEmblemTexCoords (Runtime property descriptor)
- SectorBase.FlagSettings — DECLARES_PROPERTY → SectorBase.FlagSettings.spaceID (Runtime property descriptor)
- SectorBase.FlagSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- SectorBase.GRAPHICS — DECLARES_METHOD → SectorBase.GRAPHICS.getColorSettings (Runtime class dictionary)
- SectorBase.GRAPHICS — DECLARES_METHOD → SectorBase.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- SectorBase.GRAPHICS — DECLARES_METHOD → SectorBase.GRAPHICS.getScreenConstants (Runtime class dictionary)
- SectorBase.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.applySetting (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.applySettings (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.applyStorages (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.clear (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.clearStorages (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.confirmChanges (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.fini (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.getApplyMethod (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.getSetting (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.init (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.isSettingChanged (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.packSettings (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.previewSetting (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.revertSettings (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_METHOD → SectorBase.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- SectorBase.ISettingsCore — DECLARES_PROPERTY → SectorBase.ISettingsCore.interfaceScale (Runtime property descriptor)
- SectorBase.ISettingsCore — DECLARES_PROPERTY → SectorBase.ISettingsCore.isReady (Runtime property descriptor)
- SectorBase.ISettingsCore — DECLARES_PROPERTY → SectorBase.ISettingsCore.options (Runtime property descriptor)
- SectorBase.ISettingsCore — DECLARES_PROPERTY → SectorBase.ISettingsCore.serverSettings (Runtime property descriptor)
- SectorBase.ISettingsCore — DECLARES_PROPERTY → SectorBase.ISettingsCore.storages (Runtime property descriptor)
- SectorBase.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.applyPoint (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.applyToAxis (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.applyToOrigin (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.applyV4Point (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.applyVector (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.get (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.getElement (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.invert (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.invertOrthonormal (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.lookAt (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.orthogonalProjection (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.perspectiveProjection (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.postMultiply (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.preMultiply (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.set (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.setElement (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.setIdentity (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.setRotateX (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.setRotateY (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.setRotateYPR (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.setRotateZ (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.setScale (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.setTranslate (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_METHOD → SectorBase.Matrix.setZero (Runtime class dictionary)
- SectorBase.Matrix — DECLARES_PROPERTY → SectorBase.Matrix.determinant (Runtime property descriptor)
- SectorBase.Matrix — DECLARES_PROPERTY → SectorBase.Matrix.isMirrored (Runtime property descriptor)
- SectorBase.Matrix — DECLARES_PROPERTY → SectorBase.Matrix.pitch (Runtime property descriptor)
- SectorBase.Matrix — DECLARES_PROPERTY → SectorBase.Matrix.roll (Runtime property descriptor)
- SectorBase.Matrix — DECLARES_PROPERTY → SectorBase.Matrix.scale (Runtime property descriptor)
- SectorBase.Matrix — DECLARES_PROPERTY → SectorBase.Matrix.translation (Runtime property descriptor)
- SectorBase.Matrix — DECLARES_PROPERTY → SectorBase.Matrix.yaw (Runtime property descriptor)
- SectorBase.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- SectorBase.SectorBase — DECLARES_METHOD → SectorBase.SectorBase._SectorBase__getTeamParams (Runtime class dictionary)
- SectorBase.SectorBase — DECLARES_METHOD → SectorBase.SectorBase.active (Runtime class dictionary)
- SectorBase.SectorBase — DECLARES_METHOD → SectorBase.SectorBase.isPlayerTeam (Runtime class dictionary)
- SectorBase.SectorBase — DECLARES_METHOD → SectorBase.SectorBase.onEnterWorld (Runtime class dictionary)
- SectorBase.SectorBase — DECLARES_METHOD → SectorBase.SectorBase.onLeaveWorld (Runtime class dictionary)
- SectorBase.SectorBase — DECLARES_METHOD → SectorBase.SectorBase.prerequisites (Runtime class dictionary)
- SectorBase.SectorBase — DECLARES_METHOD → SectorBase.SectorBase.set_capturingStopped (Runtime class dictionary)
- SectorBase.SectorBase — DECLARES_METHOD → SectorBase.SectorBase.set_expectedCaptureTime (Runtime class dictionary)
- SectorBase.SectorBase — DECLARES_METHOD → SectorBase.SectorBase.set_invadersCount (Runtime class dictionary)
- SectorBase.SectorBase — DECLARES_METHOD → SectorBase.SectorBase.set_isActive (Runtime class dictionary)
- SectorBase.SectorBase — DECLARES_METHOD → SectorBase.SectorBase.set_isCaptured (Runtime class dictionary)
- SectorBase.SectorBase — DECLARES_METHOD → SectorBase.SectorBase.set_pointsPercentage (Runtime class dictionary)
- SectorBase.SectorBase — INHERITS → BigWorld.Entity (Runtime class __bases__)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.angle (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.cross2D (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.distSqrTo (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.distTo (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.dot (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.flatDistSqrTo (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.flatDistTo (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.getVector (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.isFinite (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.list (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.normalise (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.scale (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.set (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.setPitchYaw (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.setVector (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.signedAngle (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_METHOD → SectorBase.Vector2.tuple (Runtime class dictionary)
- SectorBase.Vector2 — DECLARES_PROPERTY → SectorBase.Vector2.isReference (Runtime property descriptor)
- SectorBase.Vector2 — DECLARES_PROPERTY → SectorBase.Vector2.length (Runtime property descriptor)
- SectorBase.Vector2 — DECLARES_PROPERTY → SectorBase.Vector2.lengthSquared (Runtime property descriptor)
- SectorBase.Vector2 — DECLARES_PROPERTY → SectorBase.Vector2.x (Runtime property descriptor)
- SectorBase.Vector2 — DECLARES_PROPERTY → SectorBase.Vector2.y (Runtime property descriptor)
- SectorBase.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.angle (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.cross2D (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.distSqrTo (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.distTo (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.dot (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.flatDistSqrTo (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.flatDistTo (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.getVector (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.isFinite (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.isZero (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.list (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.normalise (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.scale (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.set (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.setPitchYaw (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.setVector (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.signedAngle (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_METHOD → SectorBase.Vector3.tuple (Runtime class dictionary)
- SectorBase.Vector3 — DECLARES_PROPERTY → SectorBase.Vector3.isReference (Runtime property descriptor)
- SectorBase.Vector3 — DECLARES_PROPERTY → SectorBase.Vector3.length (Runtime property descriptor)
- SectorBase.Vector3 — DECLARES_PROPERTY → SectorBase.Vector3.lengthSquared (Runtime property descriptor)
- SectorBase.Vector3 — DECLARES_PROPERTY → SectorBase.Vector3.pitch (Runtime property descriptor)
- SectorBase.Vector3 — DECLARES_PROPERTY → SectorBase.Vector3.x (Runtime property descriptor)
- SectorBase.Vector3 — DECLARES_PROPERTY → SectorBase.Vector3.y (Runtime property descriptor)
- SectorBase.Vector3 — DECLARES_PROPERTY → SectorBase.Vector3.yaw (Runtime property descriptor)
- SectorBase.Vector3 — DECLARES_PROPERTY → SectorBase.Vector3.z (Runtime property descriptor)
- SectorBase.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.cross2D (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.distSqrTo (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.distTo (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.dot (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.flatDistSqrTo (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.flatDistTo (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.getVector (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.isFinite (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.list (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.normalise (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.scale (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.set (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.setPitchYaw (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.setVector (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_METHOD → SectorBase.Vector4.tuple (Runtime class dictionary)
- SectorBase.Vector4 — DECLARES_PROPERTY → SectorBase.Vector4.isReference (Runtime property descriptor)
- SectorBase.Vector4 — DECLARES_PROPERTY → SectorBase.Vector4.length (Runtime property descriptor)
- SectorBase.Vector4 — DECLARES_PROPERTY → SectorBase.Vector4.lengthSquared (Runtime property descriptor)
- SectorBase.Vector4 — DECLARES_PROPERTY → SectorBase.Vector4.w (Runtime property descriptor)
- SectorBase.Vector4 — DECLARES_PROPERTY → SectorBase.Vector4.x (Runtime property descriptor)
- SectorBase.Vector4 — DECLARES_PROPERTY → SectorBase.Vector4.y (Runtime property descriptor)
- SectorBase.Vector4 — DECLARES_PROPERTY → SectorBase.Vector4.z (Runtime property descriptor)
- SectorBase.Vector4 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- SectorBase._SectorBaseSettingsCache — DECLARES_METHOD → SectorBase._SectorBaseSettingsCache.initSettings (Runtime class dictionary)
- SectorBase._SectorBaseSettingsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- SectorBase — IMPORTS → AnimationSequence (Runtime module namespace reference)
- SectorBase — IMPORTS → BigWorld (Runtime module namespace reference)
- SectorBase — IMPORTS → ResMgr (Runtime module namespace reference)
- SectorBase — IMPORTS → SoundGroups (Runtime module namespace reference)
- SectorBase — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:07Z | runtime_introspection | Read-only REPL inventory: 165 symbols and 167 relationships.
