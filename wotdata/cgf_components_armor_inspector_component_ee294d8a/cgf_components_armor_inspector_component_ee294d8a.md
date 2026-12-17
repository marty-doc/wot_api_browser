# cgf_components.armor_inspector_component runtime API

- Module: cgf_components.armor_inspector_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:23Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### cgf_components.armor_inspector_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ArmorInspectorComponent", 
    "ArmorInspectorSystem", 
    "BigWorld", 
    "CGF", 
    "GRAPHICS", 
    "HangarVehicle", 
    "IS_CGF_DUMP", 
    "IS_EDITOR", 
    "ISettingsCore", 
    "R", 
    "_PendingShow", 
    "_logger", 
    "absolute_import", 
    "armor_inspector", 
    "backport", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "nextTick", 
    "registerComponent", 
    "typing"
  ]
}

### cgf_components.armor_inspector_component.ArmorInspectorComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.armor_inspector_component.ArmorInspectorSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "HangarVehicleAccess", 
    "InspectorActivated", 
    "InspectorDeactivated", 
    "Reactions", 
    "_clientColorSettingsChanged", 
    "_registerAttachmentsUpdates", 
    "_retryPending", 
    "_setSettings", 
    "_settingsCore", 
    "_show", 
    "_showImpl", 
    "_unregisterAttachmentsUpdates", 
    "onAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.armor_inspector_component.ArmorInspectorSystem._clientColorSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.ArmorInspectorSystem._registerAttachmentsUpdates

- Kind: method
- Signature: (self, vehicle, armorInspector, gameObject, tierModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "armorInspector", 
      "gameObject", 
      "tierModel"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.ArmorInspectorSystem._retryPending

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.armor_inspector_component.ArmorInspectorSystem._setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.ArmorInspectorSystem._show

- Kind: method
- Signature: (self, vehicle, gameObject, tierModel, showProbability, withFade)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicle", 
      "gameObject", 
      "tierModel", 
      "showProbability", 
      "withFade"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.ArmorInspectorSystem._showImpl

- Kind: method
- Signature: (self, vehicle, gameObject, tierModel, showProbability, withFade)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicle", 
      "gameObject", 
      "tierModel", 
      "showProbability", 
      "withFade"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.ArmorInspectorSystem._unregisterAttachmentsUpdates

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.ArmorInspectorSystem.onAdded

- Kind: method
- Signature: (self, gameObject, armorInspector, vehicleAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "armorInspector", 
      "vehicleAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.ArmorInspectorSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.ArmorInspectorSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.ArmorInspectorSystem.onRemoved

- Kind: method
- Signature: (self, gameObject, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.ArmorInspectorSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ArmorInspectorSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/armor_inspector_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.GRAPHICS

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

### cgf_components.armor_inspector_component.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.GRAPHICS", 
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

### cgf_components.armor_inspector_component.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.GRAPHICS", 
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

### cgf_components.armor_inspector_component.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.GRAPHICS", 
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

### cgf_components.armor_inspector_component.HangarVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HangarVehicle__changeVehicleModelTransform", 
    "_HangarVehicle__onSpaceCreated", 
    "_HangarVehicle__resetVehicleModelTransform", 
    "_setStartValues", 
    "hangarSpace", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick"
  ], 
  "bases": [
    "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
  ]
}

### cgf_components.armor_inspector_component.HangarVehicle._HangarVehicle__changeVehicleModelTransform

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HangarVehicle.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.HangarVehicle._HangarVehicle__onSpaceCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HangarVehicle.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.HangarVehicle._HangarVehicle__resetVehicleModelTransform

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HangarVehicle.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.HangarVehicle._setStartValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HangarVehicle.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.HangarVehicle.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HangarVehicle.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.HangarVehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HangarVehicle.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.HangarVehicle.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.HangarVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HangarVehicle.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.IS_CGF_DUMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.armor_inspector_component.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.armor_inspector_component.ISettingsCore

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

### cgf_components.armor_inspector_component.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

### cgf_components.armor_inspector_component.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

### cgf_components.armor_inspector_component.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

### cgf_components.armor_inspector_component.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

### cgf_components.armor_inspector_component.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore"
}

### cgf_components.armor_inspector_component.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component.ISettingsCore", 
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

### cgf_components.armor_inspector_component._PendingShow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_PendingShow(vehicleID, gameObject, tierModel, showProbability, withFade)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "gameObject", 
    "showProbability", 
    "tierModel", 
    "vehicleID", 
    "withFade"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### cgf_components.armor_inspector_component._PendingShow._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component._PendingShow", 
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

### cgf_components.armor_inspector_component._PendingShow._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _PendingShow object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component._PendingShow", 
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

### cgf_components.armor_inspector_component._PendingShow._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _PendingShow object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "cgf_components.armor_inspector_component._PendingShow", 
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

### cgf_components.armor_inspector_component._PendingShow.gameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component._PendingShow"
}

### cgf_components.armor_inspector_component._PendingShow.showProbability

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component._PendingShow"
}

### cgf_components.armor_inspector_component._PendingShow.tierModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component._PendingShow"
}

### cgf_components.armor_inspector_component._PendingShow.vehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component._PendingShow"
}

### cgf_components.armor_inspector_component._PendingShow.withFade

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.armor_inspector_component._PendingShow"
}

### cgf_components.armor_inspector_component._logger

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

### cgf_components.armor_inspector_component.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.armor_inspector_component.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.armor_inspector_component.registerComponent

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

- cgf_components.armor_inspector_component.ArmorInspectorComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.armor_inspector_component.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.armor_inspector_component.ArmorInspectorSystem._clientColorSettingsChanged (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.armor_inspector_component.ArmorInspectorSystem._registerAttachmentsUpdates (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.armor_inspector_component.ArmorInspectorSystem._retryPending (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.armor_inspector_component.ArmorInspectorSystem._setSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.armor_inspector_component.ArmorInspectorSystem._show (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.armor_inspector_component.ArmorInspectorSystem._showImpl (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.armor_inspector_component.ArmorInspectorSystem._unregisterAttachmentsUpdates (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.armor_inspector_component.ArmorInspectorSystem.onAdded (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.armor_inspector_component.ArmorInspectorSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.armor_inspector_component.ArmorInspectorSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.armor_inspector_component.ArmorInspectorSystem.onRemoved (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem — DECLARES_METHOD → cgf_components.armor_inspector_component.ArmorInspectorSystem.update (Runtime class dictionary)
- cgf_components.armor_inspector_component.ArmorInspectorSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.armor_inspector_component.GRAPHICS — DECLARES_METHOD → cgf_components.armor_inspector_component.GRAPHICS.getColorSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.GRAPHICS — DECLARES_METHOD → cgf_components.armor_inspector_component.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.GRAPHICS — DECLARES_METHOD → cgf_components.armor_inspector_component.GRAPHICS.getScreenConstants (Runtime class dictionary)
- cgf_components.armor_inspector_component.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- cgf_components.armor_inspector_component.HangarVehicle — DECLARES_METHOD → cgf_components.armor_inspector_component.HangarVehicle._HangarVehicle__changeVehicleModelTransform (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle — DECLARES_METHOD → cgf_components.armor_inspector_component.HangarVehicle._HangarVehicle__onSpaceCreated (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle — DECLARES_METHOD → cgf_components.armor_inspector_component.HangarVehicle._HangarVehicle__resetVehicleModelTransform (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle — DECLARES_METHOD → cgf_components.armor_inspector_component.HangarVehicle._setStartValues (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle — DECLARES_METHOD → cgf_components.armor_inspector_component.HangarVehicle.onEnterWorld (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle — DECLARES_METHOD → cgf_components.armor_inspector_component.HangarVehicle.onLeaveWorld (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle — DECLARES_METHOD → cgf_components.armor_inspector_component.HangarVehicle.onMouseClick (Runtime class dictionary)
- cgf_components.armor_inspector_component.HangarVehicle — INHERITS → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle (Runtime class __bases__)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.applySetting (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.applySettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.applyStorages (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.clear (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.clearStorages (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.confirmChanges (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.fini (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.getApplyMethod (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.getSetting (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.init (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.isSettingChanged (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.packSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.previewSetting (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.revertSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_METHOD → cgf_components.armor_inspector_component.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_PROPERTY → cgf_components.armor_inspector_component.ISettingsCore.interfaceScale (Runtime property descriptor)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_PROPERTY → cgf_components.armor_inspector_component.ISettingsCore.isReady (Runtime property descriptor)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_PROPERTY → cgf_components.armor_inspector_component.ISettingsCore.options (Runtime property descriptor)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_PROPERTY → cgf_components.armor_inspector_component.ISettingsCore.serverSettings (Runtime property descriptor)
- cgf_components.armor_inspector_component.ISettingsCore — DECLARES_PROPERTY → cgf_components.armor_inspector_component.ISettingsCore.storages (Runtime property descriptor)
- cgf_components.armor_inspector_component.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.armor_inspector_component._PendingShow — DECLARES_METHOD → cgf_components.armor_inspector_component._PendingShow._asdict (Runtime class dictionary)
- cgf_components.armor_inspector_component._PendingShow — DECLARES_METHOD → cgf_components.armor_inspector_component._PendingShow._make (Runtime class dictionary)
- cgf_components.armor_inspector_component._PendingShow — DECLARES_METHOD → cgf_components.armor_inspector_component._PendingShow._replace (Runtime class dictionary)
- cgf_components.armor_inspector_component._PendingShow — DECLARES_PROPERTY → cgf_components.armor_inspector_component._PendingShow.gameObject (Runtime property descriptor)
- cgf_components.armor_inspector_component._PendingShow — DECLARES_PROPERTY → cgf_components.armor_inspector_component._PendingShow.showProbability (Runtime property descriptor)
- cgf_components.armor_inspector_component._PendingShow — DECLARES_PROPERTY → cgf_components.armor_inspector_component._PendingShow.tierModel (Runtime property descriptor)
- cgf_components.armor_inspector_component._PendingShow — DECLARES_PROPERTY → cgf_components.armor_inspector_component._PendingShow.vehicleID (Runtime property descriptor)
- cgf_components.armor_inspector_component._PendingShow — DECLARES_PROPERTY → cgf_components.armor_inspector_component._PendingShow.withFade (Runtime property descriptor)
- cgf_components.armor_inspector_component._PendingShow — INHERITS → __builtin__.tuple (Runtime class __bases__)
- cgf_components.armor_inspector_component — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.armor_inspector_component — IMPORTS → BigWorld (Runtime module namespace reference)
- cgf_components.armor_inspector_component — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.armor_inspector_component — IMPORTS → armor_inspector (Runtime module namespace reference)
- cgf_components.armor_inspector_component — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- cgf_components.armor_inspector_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- cgf_components.armor_inspector_component — IMPORTS → logging (Runtime module namespace reference)
- cgf_components.armor_inspector_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:23Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 65 relationships.
