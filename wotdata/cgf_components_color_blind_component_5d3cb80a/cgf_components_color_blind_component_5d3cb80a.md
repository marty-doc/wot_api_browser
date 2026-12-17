# cgf_components.color_blind_component runtime API

- Module: cgf_components.color_blind_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:29Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### cgf_components.color_blind_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CGF", 
    "ChangeModelOnColorBlindComponent", 
    "ChangeModelOnColorBlindComponentSystem", 
    "ComponentProperty", 
    "GRAPHICS", 
    "GenericComponents", 
    "ISettingsCore", 
    "absolute_import", 
    "dependency", 
    "registerComponent", 
    "setModel", 
    "typing"
  ]
}

### cgf_components.color_blind_component.ChangeModelOnColorBlindComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "colorBlindModelPath", 
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ChangeModelAccess", 
    "ChangeModelActivated", 
    "ChangeModelDeactivated", 
    "ModelAccess", 
    "Reactions", 
    "_clientColorSettingsChanged", 
    "_settingsCore", 
    "onAdded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem._clientColorSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/color_blind_component.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem.onAdded

- Kind: method
- Signature: (self, gameObject, component, modelAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "component", 
      "modelAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/color_blind_component.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem.onRemoved

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/color_blind_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/color_blind_component.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.color_blind_component.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.color_blind_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.color_blind_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ComponentProperty"
}

### cgf_components.color_blind_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ComponentProperty"
}

### cgf_components.color_blind_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.color_blind_component.ComponentProperty"
}

### cgf_components.color_blind_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.color_blind_component.ComponentProperty"
}

### cgf_components.color_blind_component.GRAPHICS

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

### cgf_components.color_blind_component.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.GRAPHICS", 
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

### cgf_components.color_blind_component.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.GRAPHICS", 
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

### cgf_components.color_blind_component.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.GRAPHICS", 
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

### cgf_components.color_blind_component.ISettingsCore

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

### cgf_components.color_blind_component.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

### cgf_components.color_blind_component.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

### cgf_components.color_blind_component.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

### cgf_components.color_blind_component.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

### cgf_components.color_blind_component.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.color_blind_component.ISettingsCore"
}

### cgf_components.color_blind_component.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.color_blind_component.ISettingsCore", 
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

### cgf_components.color_blind_component.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.color_blind_component.setModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "gameObject", 
      "isColorBlind", 
      "queue", 
      "dynamicModelPath", 
      "colorBlindComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/color_blind_component.py", 
    "first_line": 13, 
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

- cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem — DECLARES_METHOD → cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem._clientColorSettingsChanged (Runtime class dictionary)
- cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem — DECLARES_METHOD → cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem.onAdded (Runtime class dictionary)
- cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem — DECLARES_METHOD → cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem.onRemoved (Runtime class dictionary)
- cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem — DECLARES_METHOD → cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem.update (Runtime class dictionary)
- cgf_components.color_blind_component.ChangeModelOnColorBlindComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.color_blind_component.ChangeModelOnColorBlindComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.color_blind_component.ComponentProperty — DECLARES_METHOD → cgf_components.color_blind_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.color_blind_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.color_blind_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.color_blind_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.color_blind_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.color_blind_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.color_blind_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.color_blind_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.color_blind_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.color_blind_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.color_blind_component.GRAPHICS — DECLARES_METHOD → cgf_components.color_blind_component.GRAPHICS.getColorSettings (Runtime class dictionary)
- cgf_components.color_blind_component.GRAPHICS — DECLARES_METHOD → cgf_components.color_blind_component.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- cgf_components.color_blind_component.GRAPHICS — DECLARES_METHOD → cgf_components.color_blind_component.GRAPHICS.getScreenConstants (Runtime class dictionary)
- cgf_components.color_blind_component.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.applySetting (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.applySettings (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.applyStorages (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.clear (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.clearStorages (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.confirmChanges (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.fini (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.getApplyMethod (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.getSetting (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.init (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.isSettingChanged (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.packSettings (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.previewSetting (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.revertSettings (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_METHOD → cgf_components.color_blind_component.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_PROPERTY → cgf_components.color_blind_component.ISettingsCore.interfaceScale (Runtime property descriptor)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_PROPERTY → cgf_components.color_blind_component.ISettingsCore.isReady (Runtime property descriptor)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_PROPERTY → cgf_components.color_blind_component.ISettingsCore.options (Runtime property descriptor)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_PROPERTY → cgf_components.color_blind_component.ISettingsCore.serverSettings (Runtime property descriptor)
- cgf_components.color_blind_component.ISettingsCore — DECLARES_PROPERTY → cgf_components.color_blind_component.ISettingsCore.storages (Runtime property descriptor)
- cgf_components.color_blind_component.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.color_blind_component — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.color_blind_component — IMPORTS → GenericComponents (Runtime module namespace reference)
- cgf_components.color_blind_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- cgf_components.color_blind_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:29Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 42 relationships.
