# gui.Scaleform.daapi.view.battle.shared.indicators runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.indicators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:00Z
- Symbols: 294
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.indicators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 97, 
  "attribute_names": [
    "BigWorld", 
    "CONST_CONTAINER", 
    "CROSSHAIR_VIEW_ID", 
    "DAMAGEINDICATOR", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_INDICATOR_TYPE", 
    "DEPTH_OF_Aim", 
    "DEVICE_STATES_RANGE", 
    "DEVICE_STATE_CRITICAL", 
    "DEVICE_STATE_DESTROYED", 
    "DEVICE_STATE_NORMAL", 
    "DIRECT_DETECTION_TYPE", 
    "DamageIndicatorMeta", 
    "Flash", 
    "GRAPHICS", 
    "GUI", 
    "GUI_SETTINGS", 
    "HIT_INDICATOR_MAX_ON_SCREEN", 
    "HitType", 
    "IBattleSessionProvider", 
    "IDirectionIndicator", 
    "IHitIndicator", 
    "INGAME_GUI", 
    "ISettingsCore", 
    "ISpottingIndicator", 
    "InputKeyMode", 
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "LOG_WARNING", 
    "MS_IN_SECOND", 
    "PREDICTION_INDICATOR_MAX_ON_SCREEN", 
    "PredictionIndicatorMeta", 
    "R", 
    "SCALEFORM", 
    "SIEGE_MODE_CONSTS", 
    "SOUND", 
    "SiegeModeIndicator", 
    "SiegeModeIndicatorMeta", 
    "SightPointerSpottedIndicator", 
    "SightPointerUnderScanningIndicator", 
    "SixthSenseIndicator", 
    "SixthSenseMeta", 
    "SixthSenseSound", 
    "SoftException", 
    "SoundGroups", 
    "TargetDesignatorUnspottedIndicator", 
    "VEHICLE_DEVICE_IN_COMPLEX_ITEM", 
    "VEHICLE_VIEW_STATE", 
    "VehicleMechanicKeys", 
    "_AbstractMarkerVOBuilderFactory", 
    "_ArtyDirectionIndicator", 
    "_CRITICAL_DAMAGE_TYPE_TO_CIRCLE_BG", 
    "_DIRECT_ARTY_INDICATOR_MC_NAME", 
    "_DIRECT_INDICATOR_COMPONENT", 
    "_DIRECT_INDICATOR_MC_NAME", 
    "_DIRECT_INDICATOR_SWF", 
    "_DIRECT_INDICATOR_SWF_SIZE", 
    "_DamageIndicator", 
    "_DirectionIndicator", 
    "_DirectionIndicatorMessage", 
    "_EXTENDED_BLIND_MARKER_TYPE_TO_BG", 
    "_EXTENDED_BLIND_MARKER_TYPE_TO_CIRCLE_BG", 
    "_EXTENDED_MARKER_TYPE_TO_BG", 
    "_EXTENDED_MARKER_TYPE_TO_CIRCLE_BG", 
    "_ExtendedCriticalMarkerVOBuilder", 
    "_ExtendedMarkerVOBuilder", 
    "_ExtendedMarkerVOBuilderFactory", 
    "_MARKER_LARGE_SIZE_THRESHOLD", 
    "_MARKER_SIZE_TYPE", 
    "_MARKER_SMALL_SIZE_THRESHOLD", 
    "_MARKER_TYPE", 
    "_MARKER_TYPE_TO_PRIORITY", 
    "_MarkerData", 
    "_MarkerVOBuilder", 
    "_PredictionIndicator", 
    "_SIEGE_STATE", 
    "_STANDARD_BLIND_MARKER_TYPE_TO_BG", 
    "_STANDARD_MARKER_TYPE_TO_BG", 
    "_StandardMarkerVOBuilder", 
    "_StandardMarkerVOBuilderFactory", 
    "_VIEWS_WITH_INV_CAMERA_ORIENTATION", 
    "absolute_import", 
    "avatar_getter", 
    "backport", 
    "bindSpottingIndicator", 
    "createDamageIndicator", 
    "createDirectIndicator", 
    "createPredictionIndicator", 
    "critsParserGenerator", 
    "dependency", 
    "division", 
    "hasVehicleDescrMechanic", 
    "i18n", 
    "siege_component", 
    "typing", 
    "unbindSpottingIndicator", 
    "xrange"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.CROSSHAIR_VIEW_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DAMAGEINDICATOR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "ALLY_AT_SPG", 
    "ALLY_AT_SPG_ELITE", 
    "ALLY_BOSS", 
    "ALLY_HEAVY_TANK", 
    "ALLY_HEAVY_TANK_ELITE", 
    "ALLY_LIGHT_TANK", 
    "ALLY_LIGHT_TANK_ELITE", 
    "ALLY_MEDIUM_TANK", 
    "ALLY_MEDIUM_TANK_ELITE", 
    "ALLY_SPG", 
    "ALLY_SPG_ELITE", 
    "AMMO_CIRCLE", 
    "ARTILLERY", 
    "AT_SPG", 
    "AT_SPG_ELITE", 
    "BLOCKED_BIG", 
    "BLOCKED_MEDIUM", 
    "BLOCKED_SMALL", 
    "BLOCKED_STANDARD", 
    "BLOCK_CIRCLE", 
    "BOMBER", 
    "BOSS", 
    "BUNKER_TURRET", 
    "COMMANDER_CIRCLE", 
    "CRIT", 
    "CRIT_BLIND", 
    "CRIT_CIRCLE", 
    "CRIT_CIRCLE_BLIND", 
    "DAMAGE_BIG", 
    "DAMAGE_BIG_BLIND", 
    "DAMAGE_CIRCLE", 
    "DAMAGE_CIRCLE_BLIND", 
    "DAMAGE_MEDIUM", 
    "DAMAGE_MEDIUM_BLIND", 
    "DAMAGE_SMALL", 
    "DAMAGE_SMALL_BLIND", 
    "DAMAGE_STANDARD", 
    "DAMAGE_STANDARD_BLIND", 
    "DRIVER_CIRCLE", 
    "ENGINE_CIRCLE", 
    "GUNNER_CIRCLE", 
    "GUN_CIRCLE", 
    "HEAVY_TANK", 
    "HEAVY_TANK_ELITE", 
    "LIGHT_TANK", 
    "LIGHT_TANK_ELITE", 
    "MEDIUM_TANK", 
    "MEDIUM_TANK_ELITE", 
    "RADIOMAN_CIRCLE", 
    "RADIO_CIRCLE", 
    "RELOADER_CIRCLE", 
    "SPG", 
    "SPG_ELITE", 
    "TANKS_CIRCLE", 
    "TRACKS_CIRCLE", 
    "TRIPLEX_CIRCLE", 
    "TURRET_CIRCLE", 
    "WHEEL_CIRCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DAMAGE_INDICATOR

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

### gui.Scaleform.daapi.view.battle.shared.indicators.DAMAGE_INDICATOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "EXTENDED", 
    "STANDARD"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DEPTH_OF_Aim

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DEVICE_STATE_CRITICAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DEVICE_STATE_DESTROYED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DEVICE_STATE_NORMAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DIRECT_DETECTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FORCED", 
    "ILLUMINATION_FLARE", 
    "RAYTRACE", 
    "RECON", 
    "SIGHT_POINTER_DETECTION", 
    "SIGHT_POINTER_IN_SECTOR", 
    "SPECIAL_RECON", 
    "SPECIAL_SIXTH_SENSE_TYPES", 
    "STEALTH_RADAR", 
    "UNSPOTTED"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_hideS", 
    "as_setPosition", 
    "as_setScreenSettingsS", 
    "as_setYawS", 
    "as_showExtendedS", 
    "as_showStandardS", 
    "as_updateSettingsS", 
    "destroy"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.Flash"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_hideS

- Kind: method
- Signature: (self, itemIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_setPosition

- Kind: method
- Signature: (self, posX, posY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posX", 
      "posY"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_setScreenSettingsS

- Kind: method
- Signature: (self, scale, screenWidth, screenHeight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "scale", 
      "screenWidth", 
      "screenHeight"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_setYawS

- Kind: method
- Signature: (self, itemIdx, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemIdx", 
      "yaw"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_showExtendedS

- Kind: method
- Signature: (self, itemIdx, bgStr, circleStr, frame, tankName, tankTypeStr, damageValue, isFriendlyFire, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "itemIdx", 
      "bgStr", 
      "circleStr", 
      "frame", 
      "tankName", 
      "tankTypeStr", 
      "damageValue", 
      "isFriendlyFire", 
      "priority"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_showStandardS

- Kind: method
- Signature: (self, itemIdx, bgStr, frame, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "itemIdx", 
      "bgStr", 
      "frame", 
      "priority"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_updateSettingsS

- Kind: method
- Signature: (self, isStandard, isWithTankInfo, isWithAnimation, isWithValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isStandard", 
      "isWithTankInfo", 
      "isWithAnimation", 
      "isWithValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.Flash

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.flash_wrapper.FlashComponentWrapper"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS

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

### gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.HIT_INDICATOR_MAX_ON_SCREEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.HitType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ARTY_HIT_PREDICTION", 
    "HIT_DAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "remove", 
    "setDistance", 
    "setPosition", 
    "setShape", 
    "track"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.remove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.setDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.setPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.setShape

- Kind: method
- Signature: (self, shape)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shape"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.track

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "destroy", 
    "getBeginAnimationDuration", 
    "getDuration", 
    "getHitType", 
    "hideHitDirection", 
    "invalidateSettings", 
    "setVisible", 
    "showHitDirection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.getBeginAnimationDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.getHitType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.hideHitDirection

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.invalidateSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.setVisible

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.showHitDirection

- Kind: method
- Signature: (self, idx, hitData, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "hitData", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1091, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZE

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.chat_example

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.chat_shortcuts

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.efficiencyribbons

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowBtnLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowDescText

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowSubHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.siegeModeHint

- Kind: method
- Signature: (cls, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore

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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore", 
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

### gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EnabledType", 
    "ToggleType", 
    "getIndicatorTogglesByType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator.getIndicatorTogglesByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.InputKeyMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT", 
    "IGNORE_RESULT", 
    "NO_HANDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.MS_IN_SECOND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PREDICTION_INDICATOR_MAX_ON_SCREEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_hideS", 
    "as_setPosition", 
    "as_setScreenSettingsS", 
    "as_setYawS", 
    "as_showS", 
    "destroy"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.Flash"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_hideS

- Kind: method
- Signature: (self, itemIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_setPosition

- Kind: method
- Signature: (self, posX, posY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posX", 
      "posY"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_setScreenSettingsS

- Kind: method
- Signature: (self, scale, screenWidth, screenHeight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "scale", 
      "screenWidth", 
      "screenHeight"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_setYawS

- Kind: method
- Signature: (self, itemIdx, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemIdx", 
      "yaw"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_showS

- Kind: method
- Signature: (self, itemIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SIEGE_MODE_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HYDRAULIC_CHASSIS_TYPE", 
    "SIEGE_MODE_TYPES", 
    "TRACK_WITHIN_TRACK_TYPE", 
    "TURBOSHAFT_ENGINE_TYPE", 
    "TWIN_GUN_TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_SiegeModeIndicator__createDevicesMap", 
    "_SiegeModeIndicator__getDeviceStateConverter", 
    "_SiegeModeIndicator__getDeviceStateLevel", 
    "_SiegeModeIndicator__getUIType", 
    "_SiegeModeIndicator__hasSiegeMode", 
    "_SiegeModeIndicator__hydraulicDeviceStateConverter", 
    "_SiegeModeIndicator__onBattleStarted", 
    "_SiegeModeIndicator__onCrosshairPositionChanged", 
    "_SiegeModeIndicator__onCrosshairViewChanged", 
    "_SiegeModeIndicator__onRadialMenuOpenChanged", 
    "_SiegeModeIndicator__onVehicleControlling", 
    "_SiegeModeIndicator__onVehicleStateUpdated", 
    "_SiegeModeIndicator__resetDevices", 
    "_SiegeModeIndicator__trackWithinTrackDeviceStateConverter", 
    "_SiegeModeIndicator__turboshaftDeviceStateConverter", 
    "_SiegeModeIndicator__twinGunVehicleDeviceStateConverter", 
    "_SiegeModeIndicator__updateContextAvailability", 
    "_SiegeModeIndicator__updateDestroyed", 
    "_SiegeModeIndicator__updateDevicesState", 
    "_SiegeModeIndicator__updateDevicesView", 
    "_SiegeModeIndicator__updateIndicatorView", 
    "_SiegeModeIndicator__updateRadialMenuOpened", 
    "_SiegeModeIndicator__updateSiegeState", 
    "_SiegeModeIndicator__updateVisibility", 
    "_dispose", 
    "_populate", 
    "sessionProvider", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SiegeModeIndicatorMeta.SiegeModeIndicatorMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__createDevicesMap

- Kind: method
- Signature: (vTypeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vTypeDesc"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__getDeviceStateConverter

- Kind: method
- Signature: (cls, vTypeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vTypeDesc"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__getDeviceStateLevel

- Kind: method
- Signature: (device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "device"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__getUIType

- Kind: method
- Signature: (vTypeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vTypeDesc"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__hasSiegeMode

- Kind: method
- Signature: (self, vTypeDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeDesc"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__hydraulicDeviceStateConverter

- Kind: method
- Signature: (deviceName, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "deviceName", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onBattleStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1074, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onCrosshairPositionChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1036, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onRadialMenuOpenChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__resetDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__trackWithinTrackDeviceStateConverter

- Kind: method
- Signature: (deviceName, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "deviceName", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__turboshaftDeviceStateConverter

- Kind: method
- Signature: (deviceName, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "deviceName", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__twinGunVehicleDeviceStateConverter

- Kind: method
- Signature: (deviceName, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "deviceName", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateContextAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateDestroyed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateDevicesState

- Kind: method
- Signature: (self, deviceName, _, realState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "deviceName", 
      "_", 
      "realState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1056, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateDevicesView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateIndicatorView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSmooth"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateRadialMenuOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateSiegeState

- Kind: method
- Signature: (self, siegeState, switchTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "siegeState", 
      "switchTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1094, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setAutoSiegeModeStateS", 
    "as_setSiegeModeTypeS", 
    "as_setVisibleS", 
    "as_switchSiegeStateS", 
    "as_switchSiegeStateSnapshotS", 
    "as_updateDeviceStateS", 
    "as_updateLayoutS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_setAutoSiegeModeStateS

- Kind: method
- Signature: (self, siegeState, moduleState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "siegeState", 
      "moduleState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SiegeModeIndicatorMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_setSiegeModeTypeS

- Kind: method
- Signature: (self, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SiegeModeIndicatorMeta.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_setVisibleS

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SiegeModeIndicatorMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_switchSiegeStateS

- Kind: method
- Signature: (self, totalTime, leftTime, siegeState, moduleState, isSmooth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "totalTime", 
      "leftTime", 
      "siegeState", 
      "moduleState", 
      "isSmooth"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SiegeModeIndicatorMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_switchSiegeStateSnapshotS

- Kind: method
- Signature: (self, totalTime, leftTime, siegeState, moduleState, isSmooth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "totalTime", 
      "leftTime", 
      "siegeState", 
      "moduleState", 
      "isSmooth"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SiegeModeIndicatorMeta.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_updateDeviceStateS

- Kind: method
- Signature: (self, deviceName, deviceState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deviceName", 
      "deviceState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SiegeModeIndicatorMeta.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_updateLayoutS

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SiegeModeIndicatorMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SightPointerSpottedIndicator__SOUND_SPOTTED", 
    "_SightPointerSpottedIndicator__isEnabled", 
    "_SightPointerSpottedIndicator__toggle", 
    "_dispose", 
    "_populate", 
    "getIndicatorTogglesByType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta", 
    "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._SightPointerSpottedIndicator__isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._SightPointerSpottedIndicator__toggle

- Kind: method
- Signature: (self, isVisible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "force"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator.getIndicatorTogglesByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SightPointerUnderScanningIndicator__SFX_WARNING_OFF", 
    "_SightPointerUnderScanningIndicator__SFX_WARNING_ON", 
    "_SightPointerUnderScanningIndicator__SFX_WARNING_STATE", 
    "_SightPointerUnderScanningIndicator__SFX_WARNING_STATE_OFF", 
    "_SightPointerUnderScanningIndicator__SFX_WARNING_STATE_ON", 
    "_SightPointerUnderScanningIndicator__isEnabled", 
    "_SightPointerUnderScanningIndicator__toggle", 
    "_dispose", 
    "_populate", 
    "getIndicatorTogglesByType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta", 
    "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._SightPointerUnderScanningIndicator__isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._SightPointerUnderScanningIndicator__toggle

- Kind: method
- Signature: (self, isVisible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "force"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator.getIndicatorTogglesByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SixthSenseIndicator__onVehicleControlling", 
    "_SixthSenseIndicator__setBound", 
    "_SixthSenseIndicator__updateBinding", 
    "_dispose", 
    "_isSixthSenseEnabled", 
    "_populate", 
    "_sixthSense10sOriginalDispose", 
    "_sixthSense10sOriginalToggle", 
    "_sixthSenseToggle", 
    "getIndicatorTogglesByType", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta", 
    "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._SixthSenseIndicator__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._SixthSenseIndicator__setBound

- Kind: method
- Signature: (self, shouldBind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shouldBind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._SixthSenseIndicator__updateBinding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_msixth_sense_10_seconds/mod_msixth_sense_10_seconds.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._isSixthSenseEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._sixthSense10sOriginalDispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._sixthSense10sOriginalToggle

- Kind: method
- Signature: (self, isVisible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "force"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._sixthSenseToggle

- Kind: method
- Signature: (self, is_visible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "is_visible", 
      "force"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "C:/Python27/Scripts/wotmod/mod_msixth_sense_10_seconds/mod_msixth_sense_10_seconds.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator.getIndicatorTogglesByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_hideS", 
    "as_showS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta.as_hideS

- Kind: method
- Signature: (self, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SixthSenseMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta.as_showS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SixthSenseMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SixthSenseSound__onSettingsChanged", 
    "_SixthSenseSound__sessionProvider", 
    "_SixthSenseSound__settingsCore", 
    "_SixthSenseSound__updateSoundEvent", 
    "fini", 
    "init", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound._SixthSenseSound__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound._SixthSenseSound__updateSoundEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound.play

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_TargetDesignatorUnspottedIndicator__isEnabled", 
    "_TargetDesignatorUnspottedIndicator__toggle", 
    "_dispose", 
    "_populate", 
    "getIndicatorTogglesByType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta", 
    "gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._TargetDesignatorUnspottedIndicator__isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._TargetDesignatorUnspottedIndicator__toggle

- Kind: method
- Signature: (self, isVisible, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "force"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator.getIndicatorTogglesByType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildMarkerVO", 
    "getVOBuilder"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory.buildMarkerVO

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory.getVOBuilder

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "remove", 
    "setPosition", 
    "setShape", 
    "setVisibility", 
    "track"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.Flash", 
    "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.remove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.setPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.setShape

- Kind: method
- Signature: (self, shape)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shape"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.setVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.track

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DIRECT_ARTY_INDICATOR_MC_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DIRECT_INDICATOR_COMPONENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DIRECT_INDICATOR_MC_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DIRECT_INDICATOR_SWF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_BEGIN_ANIMATION_DURATION", 
    "_BEGIN_ANIMATION_FRAMES", 
    "_DAMAGE_INDICATOR_ANIMATION_DURATION", 
    "_DAMAGE_INDICATOR_COMPONENT", 
    "_DAMAGE_INDICATOR_FRAME_RATE", 
    "_DAMAGE_INDICATOR_MC_NAME", 
    "_DAMAGE_INDICATOR_SWF", 
    "_DAMAGE_INDICATOR_SWF_SIZE", 
    "_DAMAGE_INDICATOR_TOTAL_FRAMES", 
    "_DEFAULT_DAMAGE_INDICATOR_TYPE", 
    "_DamageIndicator__onCrosshairPositionChanged", 
    "_DamageIndicator__onCrosshairViewChanged", 
    "_DamageIndicator__setMarkersScale", 
    "_DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod", 
    "_getIndicatorType", 
    "destroy", 
    "getBeginAnimationDuration", 
    "getDuration", 
    "getHitType", 
    "hideHitDirection", 
    "invalidateSettings", 
    "sessionProvider", 
    "settingsCore", 
    "showHitDirection"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta", 
    "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__onCrosshairPositionChanged

- Kind: method
- Signature: (self, posX, posY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posX", 
      "posY"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__setMarkersScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod

- Kind: method
- Signature: (self, indicatorType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicatorType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._getIndicatorType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.getBeginAnimationDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.getHitType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.hideHitDirection

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.invalidateSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.showHitDirection

- Kind: method
- Signature: (self, idx, hitData, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "hitData", 
      "timeLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "remove", 
    "setDistance", 
    "setPosition", 
    "setShape", 
    "setVisibility", 
    "track"
  ], 
  "bases": [
    "gui.Scaleform.flash_wrapper.Flash", 
    "gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.remove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setShape

- Kind: method
- Signature: (self, shape)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shape"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.track

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicatorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicatorMessage.setMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicatorMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getCircleBackground", 
    "_getCritType", 
    "_getDamageLabel", 
    "_makeCritType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._getCircleBackground

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._getCritType

- Kind: method
- Signature: (mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mask"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._getDamageLabel

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._makeCritType

- Kind: method
- Signature: (mask, isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mask", 
      "isAlly"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBackground", 
    "_getCircleBackground", 
    "_getDamageLabel", 
    "_getSizeType", 
    "_getTankType", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getBackground

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getCircleBackground

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getDamageLabel

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getSizeType

- Kind: method
- Signature: (self, hp, damage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hp", 
      "damage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getTankType

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder.buildVO

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilderFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getVOBuilder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilderFactory.getVOBuilder

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilderFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MARKER_LARGE_SIZE_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MARKER_SIZE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LARGE", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MARKER_SMALL_SIZE_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MARKER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BLOCKED_DAMAGE", 
    "CRITICAL_DAMAGE", 
    "HP_ALLAY_DAMAGE", 
    "HP_DAMAGE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MarkerData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_MarkerData__getMarkerType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MarkerData._MarkerData__getMarkerType

- Kind: method
- Signature: (hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._MarkerData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hitData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBackground", 
    "_getIndicatorFrameRate", 
    "buildVO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder._getBackground

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder._getIndicatorFrameRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder.buildVO

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_PREDICTION_INDICATOR_COMPONENT", 
    "_PREDICTION_INDICATOR_MAX_DUR", 
    "_PREDICTION_INDICATOR_MC_NAME", 
    "_PREDICTION_INDICATOR_SWF", 
    "_PREDICTION_INDICATOR_SWF_SIZE", 
    "_PredictionIndicator__onCrosshairPositionChanged", 
    "_PredictionIndicator__onCrosshairViewChanged", 
    "_PredictionIndicator__setMarkersScale", 
    "destroy", 
    "getBeginAnimationDuration", 
    "getDuration", 
    "getHitType", 
    "hideHitDirection", 
    "sessionProvider", 
    "settingsCore", 
    "showHitDirection"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta", 
    "gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator._PredictionIndicator__onCrosshairPositionChanged

- Kind: method
- Signature: (self, posX, posY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posX", 
      "posY"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator._PredictionIndicator__onCrosshairViewChanged

- Kind: method
- Signature: (self, viewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator._PredictionIndicator__setMarkersScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.getBeginAnimationDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.getHitType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.hideHitDirection

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.showHitDirection

- Kind: method
- Signature: (self, idx, hitData, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "hitData", 
      "timeLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getBackground"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilder._getBackground

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilderFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getVOBuilder"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilderFactory.getVOBuilder

- Kind: method
- Signature: (self, markerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilderFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "markerData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.bindSpottingIndicator

- Kind: function
- Signature: (indicator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "indicator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.createDamageIndicator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.createDirectIndicator

- Kind: function
- Signature: (swf=battleDirectionIndicatorApp.swf, mcName=_root.directionalIndicatorMc)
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
    "defaults": [
      "battleDirectionIndicatorApp.swf", 
      "_root.directionalIndicatorMc"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.createPredictionIndicator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/indicators.py", 
    "first_line": 1275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.critsParserGenerator

- Kind: function
- Signature: (mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mask"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/crits_mask_parser.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.hasVehicleDescrMechanic

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescriptor", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.unbindSpottingIndicator

- Kind: function
- Signature: (indicator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "indicator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spotting_indicators_ctrl.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.indicators.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.CROSSHAIR_VIEW_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.DAMAGEINDICATOR — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.DAMAGE_INDICATOR_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.DAMAGE_INDICATOR — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_setPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_setScreenSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_setYawS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_showExtendedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_showStandardS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.as_updateSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta — INHERITS → gui.Scaleform.flash_wrapper.Flash (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.Flash — INHERITS → gui.Scaleform.flash_wrapper.FlashComponentWrapper (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.HitType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.setDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.setPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.setShape (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator.track (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.getBeginAnimationDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.getDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.getHitType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.hideHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.invalidateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.setVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator.showHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.IHitIndicator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.INGAME_GUI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.ISpottingIndicator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.InputKeyMode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_setPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_setScreenSettingsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_setYawS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta — INHERITS → gui.Scaleform.flash_wrapper.Flash (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SIEGE_MODE_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SOUND — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_setAutoSiegeModeStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_setSiegeModeTypeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_setVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_switchSiegeStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_switchSiegeStateSnapshotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_updateDeviceStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta.as_updateLayoutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicatorMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__createDevicesMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__getDeviceStateConverter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__getDeviceStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__getUIType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__hasSiegeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__hydraulicDeviceStateConverter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onBattleStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onCrosshairPositionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onRadialMenuOpenChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__resetDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__trackWithinTrackDeviceStateConverter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__turboshaftDeviceStateConverter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__twinGunVehicleDeviceStateConverter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateContextAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateDevicesState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateDevicesView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateIndicatorView (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateRadialMenuOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateSiegeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._SiegeModeIndicator__updateVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SiegeModeIndicator — INHERITS → gui.Scaleform.daapi.view.meta.SiegeModeIndicatorMeta.SiegeModeIndicatorMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._SightPointerSpottedIndicator__isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._SightPointerSpottedIndicator__toggle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator — INHERITS → gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerSpottedIndicator — INHERITS → gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._SightPointerUnderScanningIndicator__isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._SightPointerUnderScanningIndicator__toggle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator — INHERITS → gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SightPointerUnderScanningIndicator — INHERITS → gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._SixthSenseIndicator__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._SixthSenseIndicator__setBound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._SixthSenseIndicator__updateBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._isSixthSenseEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._sixthSense10sOriginalDispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._sixthSense10sOriginalToggle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator._sixthSenseToggle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator — INHERITS → gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseIndicator — INHERITS → gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound._SixthSenseSound__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound._SixthSenseSound__updateSoundEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound.play (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.SixthSenseSound — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._TargetDesignatorUnspottedIndicator__isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._TargetDesignatorUnspottedIndicator__toggle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator.getIndicatorTogglesByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator — INHERITS → gui.Scaleform.daapi.view.meta.SixthSenseMeta.SixthSenseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.TargetDesignatorUnspottedIndicator — INHERITS → gui.battle_control.controllers.spotting_indicators_ctrl.ISpottingIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory.buildMarkerVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory.getVOBuilder (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.setPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.setShape (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.setVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator.track (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._ArtyDirectionIndicator — INHERITS → gui.Scaleform.flash_wrapper.Flash (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__onCrosshairPositionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__setMarkersScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._DamageIndicator__setUpVOBuilderFactoryAndUpdateMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator._getIndicatorType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.getBeginAnimationDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.getDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.getHitType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.hideHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.invalidateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator.showHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators.DamageIndicatorMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._DamageIndicator — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicatorMessage — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicatorMessage.setMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicatorMessage — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setShape (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.setVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator.track (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators.IDirectionIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._DirectionIndicator — INHERITS → gui.Scaleform.flash_wrapper.Flash (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._getCircleBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._getCritType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._getDamageLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder._makeCritType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedCriticalMarkerVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilderFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilderFactory.getVOBuilder (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilderFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getCircleBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getDamageLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getSizeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder._getTankType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._ExtendedMarkerVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._MARKER_SIZE_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._MARKER_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._MarkerData — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._MarkerData._MarkerData__getMarkerType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._MarkerData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder._getBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder._getIndicatorFrameRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator._PredictionIndicator__onCrosshairPositionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator._PredictionIndicator__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator._PredictionIndicator__setMarkersScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.getBeginAnimationDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.getDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.getHitType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.hideHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator.showHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators.PredictionIndicatorMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._PredictionIndicator — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.base.IHitIndicator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE.getMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._SIEGE_STATE.toString (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilderFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilderFactory.getVOBuilder (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilderFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators._AbstractMarkerVOBuilderFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilder._getBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.indicators._StandardMarkerVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.indicators._MarkerVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.indicators — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.indicators — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators — IMPORTS → GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators — IMPORTS → SCALEFORM (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators — IMPORTS → gui.Scaleform.daapi.view.battle.shared.legacy_mechanics.siege_component (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.indicators — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:00Z | runtime_introspection | Read-only REPL inventory: 294 symbols and 286 relationships.
