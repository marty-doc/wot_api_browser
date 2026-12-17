# cgf_components.attack_artillery_fort_components runtime API

- Module: cgf_components.attack_artillery_fort_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:24Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### cgf_components.attack_artillery_fort_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ArtilleryFortColorComponent", 
    "AttackArtilleryFortColorSystem", 
    "CGF", 
    "ColorComponent", 
    "ColorSystem", 
    "ComponentProperty", 
    "EntityGOSync", 
    "GRAPHICS", 
    "GenericComponents", 
    "IS_CGF_DUMP", 
    "IS_CLIENT", 
    "ISettingsCore", 
    "Math", 
    "absolute_import", 
    "dependency", 
    "hexARGBToRGBAFloatColor", 
    "registerComponent"
  ]
}

### cgf_components.attack_artillery_fort_components.ArtilleryFortColorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "colorComponent", 
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ColorAccess", 
    "EntitySyncAccess", 
    "FortColorActivated", 
    "FortColorDeactivated", 
    "FortColorIterate", 
    "Reactions", 
    "_AttackArtilleryFortColorSystem__settingsCore", 
    "changeColor", 
    "colorSettingsChanged", 
    "handleColorComponentAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.changeColor

- Kind: method
- Signature: (self, fortColor, entitySyncAccess, colorAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fortColor", 
      "entitySyncAccess", 
      "colorAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.colorSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.handleColorComponentAdded

- Kind: method
- Signature: (self, gameObject, fortColor, entitySyncAccess, colorAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameObject", 
      "fortColor", 
      "entitySyncAccess", 
      "colorAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.attack_artillery_fort_components.ColorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "color", 
    "colorParamName", 
    "domain", 
    "editorTitle", 
    "group", 
    "model"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.attack_artillery_fort_components.ColorSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ColorActivated", 
    "ColorIterate", 
    "ModelAccess", 
    "Reactions", 
    "handleColorComponentAdded", 
    "processingHandler", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.attack_artillery_fort_components.ColorSystem.handleColorComponentAdded

- Kind: method
- Signature: (self, colorComponent, modelAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ColorSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "colorComponent", 
      "modelAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.attack_artillery_fort_components.ColorSystem.processingHandler

- Kind: method
- Signature: (self, colorComponent, modelAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ColorSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "colorComponent", 
      "modelAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.attack_artillery_fort_components.ColorSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ColorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/attack_artillery_fort_components.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.attack_artillery_fort_components.ComponentProperty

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

### cgf_components.attack_artillery_fort_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ComponentProperty", 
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

### cgf_components.attack_artillery_fort_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ComponentProperty"
}

### cgf_components.attack_artillery_fort_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ComponentProperty"
}

### cgf_components.attack_artillery_fort_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ComponentProperty"
}

### cgf_components.attack_artillery_fort_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ComponentProperty"
}

### cgf_components.attack_artillery_fort_components.EntityGOSync

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "entity"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.attack_artillery_fort_components.EntityGOSync.entity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.EntityGOSync"
}

### cgf_components.attack_artillery_fort_components.GRAPHICS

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

### cgf_components.attack_artillery_fort_components.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.GRAPHICS", 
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

### cgf_components.attack_artillery_fort_components.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.GRAPHICS", 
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

### cgf_components.attack_artillery_fort_components.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.GRAPHICS", 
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

### cgf_components.attack_artillery_fort_components.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.attack_artillery_fort_components.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.attack_artillery_fort_components.ISettingsCore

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

### cgf_components.attack_artillery_fort_components.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

### cgf_components.attack_artillery_fort_components.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

### cgf_components.attack_artillery_fort_components.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

### cgf_components.attack_artillery_fort_components.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

### cgf_components.attack_artillery_fort_components.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore"
}

### cgf_components.attack_artillery_fort_components.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.attack_artillery_fort_components.ISettingsCore", 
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

### cgf_components.attack_artillery_fort_components.hexARGBToRGBAFloatColor

- Kind: function
- Signature: (hexColor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hexColor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/gui_utils.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.attack_artillery_fort_components.registerComponent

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_components.attack_artillery_fort_components.ArtilleryFortColorComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.changeColor (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.colorSettingsChanged (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.handleColorComponentAdded (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem.update (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.AttackArtilleryFortColorSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.ColorComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.ColorSystem — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ColorSystem.handleColorComponentAdded (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ColorSystem — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ColorSystem.processingHandler (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ColorSystem — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ColorSystem.update (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ColorSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.ComponentProperty — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.attack_artillery_fort_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.attack_artillery_fort_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.attack_artillery_fort_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ComponentProperty — DECLARES_PROPERTY → cgf_components.attack_artillery_fort_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.EntityGOSync — DECLARES_PROPERTY → cgf_components.attack_artillery_fort_components.EntityGOSync.entity (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.EntityGOSync — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.GRAPHICS — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.GRAPHICS.getColorSettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.GRAPHICS — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.GRAPHICS — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.GRAPHICS.getScreenConstants (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.applySetting (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.applySettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.applyStorages (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.clear (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.clearStorages (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.confirmChanges (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.fini (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.getApplyMethod (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.getSetting (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.init (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.isSettingChanged (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.packSettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.previewSetting (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.revertSettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_METHOD → cgf_components.attack_artillery_fort_components.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_PROPERTY → cgf_components.attack_artillery_fort_components.ISettingsCore.interfaceScale (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_PROPERTY → cgf_components.attack_artillery_fort_components.ISettingsCore.isReady (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_PROPERTY → cgf_components.attack_artillery_fort_components.ISettingsCore.options (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_PROPERTY → cgf_components.attack_artillery_fort_components.ISettingsCore.serverSettings (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ISettingsCore — DECLARES_PROPERTY → cgf_components.attack_artillery_fort_components.ISettingsCore.storages (Runtime property descriptor)
- cgf_components.attack_artillery_fort_components.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.attack_artillery_fort_components — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.attack_artillery_fort_components — IMPORTS → GenericComponents (Runtime module namespace reference)
- cgf_components.attack_artillery_fort_components — IMPORTS → Math (Runtime module namespace reference)
- cgf_components.attack_artillery_fort_components — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:24Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 51 relationships.
