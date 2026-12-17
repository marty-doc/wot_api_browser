# AreaOfEffect runtime API

- Module: AreaOfEffect
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:20Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### AreaOfEffect

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AnimationSequence", 
    "AoeEffects", 
    "AreaOfEffect", 
    "AreaShow", 
    "BigWorld", 
    "CGF", 
    "CombatSelectedArea", 
    "EVENT_BUS_SCOPE", 
    "EffectRunner", 
    "GRAPHICS", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "List", 
    "MarkersManagerEvent", 
    "Math", 
    "Optional", 
    "OrderTypes", 
    "SequenceIDGenerator", 
    "absolute_import", 
    "avatar_getter", 
    "collideDynamicAndStatic", 
    "dependency", 
    "g_eventBus", 
    "getValueWithDeviationInPercent", 
    "math", 
    "math_utils", 
    "partial", 
    "random", 
    "vehicles", 
    "viewvalues", 
    "xrange"
  ]
}

### AreaOfEffect.AoeEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTION", 
    "POSTSTART", 
    "START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AreaOfEffect.AreaOfEffect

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

### AreaOfEffect.AreaOfEffect._AreaOfEffect__destroyAreaGO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.AreaOfEffect", 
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

### AreaOfEffect.AreaOfEffect._AreaOfEffect__onAreaGOLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.AreaOfEffect", 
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

### AreaOfEffect.AreaOfEffect._AreaOfEffect__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.AreaOfEffect", 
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

### AreaOfEffect.AreaOfEffect._adjustedDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

### AreaOfEffect.AreaOfEffect._areaDestroy

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.AreaOfEffect", 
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

### AreaOfEffect.AreaOfEffect._direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

### AreaOfEffect.AreaOfEffect._isAreaVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.AreaOfEffect", 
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

### AreaOfEffect.AreaOfEffect._isAttackerEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.AreaOfEffect", 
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

### AreaOfEffect.AreaOfEffect._isMarkersManagerReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

### AreaOfEffect.AreaOfEffect._onMarkersCreated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.AreaOfEffect", 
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

### AreaOfEffect.AreaOfEffect._showArea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.AreaOfEffect", 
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

### AreaOfEffect.AreaOfEffect._showMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.AreaOfEffect", 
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

### AreaOfEffect.AreaOfEffect.areaColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.AreaOfEffect"
}

### AreaOfEffect.AreaOfEffect.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.AreaOfEffect", 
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

### AreaOfEffect.AreaOfEffect.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.AreaOfEffect", 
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

### AreaOfEffect.AreaShow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ALWAYS", 
    "BEFORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AreaOfEffect.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AreaOfEffect.EffectRunner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "GRAVITY", 
    "MAX_SHOTS", 
    "RAY_CAST_HEIGHT", 
    "SHELL_VELOCITY", 
    "SHOT_HEIGHT", 
    "_play", 
    "areaColor", 
    "playEffect", 
    "prerequisites"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AreaOfEffect.EffectRunner._play

- Kind: method
- Signature: (self, playID, effect, targetPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.EffectRunner", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playID", 
      "effect", 
      "targetPosition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaOfEffect.EffectRunner.areaColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.EffectRunner"
}

### AreaOfEffect.EffectRunner.playEffect

- Kind: method
- Signature: (self, effectType, position, radius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.EffectRunner", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effectType", 
      "position", 
      "radius"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaOfEffect.EffectRunner.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.EffectRunner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AreaOfEffect.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaOfEffect.GRAPHICS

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

### AreaOfEffect.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.GRAPHICS", 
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

### AreaOfEffect.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.GRAPHICS", 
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

### AreaOfEffect.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.GRAPHICS", 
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

### AreaOfEffect.IBattleSessionProvider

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

### AreaOfEffect.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

### AreaOfEffect.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

### AreaOfEffect.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

### AreaOfEffect.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

### AreaOfEffect.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

### AreaOfEffect.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.IBattleSessionProvider"
}

### AreaOfEffect.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.IBattleSessionProvider", 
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

### AreaOfEffect.ISettingsCore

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

### AreaOfEffect.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.ISettingsCore"
}

### AreaOfEffect.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.ISettingsCore"
}

### AreaOfEffect.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.ISettingsCore"
}

### AreaOfEffect.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.ISettingsCore"
}

### AreaOfEffect.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.ISettingsCore"
}

### AreaOfEffect.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.ISettingsCore", 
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

### AreaOfEffect.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### AreaOfEffect.MarkersManagerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MARKERS_CREATED", 
    "getMarkersManager"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### AreaOfEffect.MarkersManagerEvent.getMarkersManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.MarkersManagerEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/events.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaOfEffect.OrderTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "RANDOM", 
    "SEQUENTIALLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "values"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### AreaOfEffect.OrderTypes.values

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.OrderTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaOfEffect.SequenceIDGenerator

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

### AreaOfEffect.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.SequenceIDGenerator", 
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

### AreaOfEffect.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.SequenceIDGenerator"
}

### AreaOfEffect.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.SequenceIDGenerator", 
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

### AreaOfEffect.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AreaOfEffect.SequenceIDGenerator", 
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

### AreaOfEffect.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AreaOfEffect.SequenceIDGenerator"
}

### AreaOfEffect.collideDynamicAndStatic

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "startPoint", 
      "endPoint", 
      "exceptIDs", 
      "collisionFlags", 
      "skipGun"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "128", 
      "False"
    ], 
    "filename": "scripts/client/ProjectileMover.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaOfEffect.getValueWithDeviationInPercent

- Kind: function
- Signature: (value, deviation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "deviation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/random_utils.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AreaOfEffect.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AreaOfEffect.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AreaOfEffect.xrange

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

- AreaOfEffect.AoeEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- AreaOfEffect.AreaOfEffect — DECLARES_METHOD → AreaOfEffect.AreaOfEffect._AreaOfEffect__destroyAreaGO (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect — DECLARES_METHOD → AreaOfEffect.AreaOfEffect._AreaOfEffect__onAreaGOLoaded (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect — DECLARES_METHOD → AreaOfEffect.AreaOfEffect._AreaOfEffect__onSettingsChanged (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect — DECLARES_METHOD → AreaOfEffect.AreaOfEffect._areaDestroy (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect — DECLARES_METHOD → AreaOfEffect.AreaOfEffect._isAreaVisible (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect — DECLARES_METHOD → AreaOfEffect.AreaOfEffect._isAttackerEnemy (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect — DECLARES_METHOD → AreaOfEffect.AreaOfEffect._onMarkersCreated (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect — DECLARES_METHOD → AreaOfEffect.AreaOfEffect._showArea (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect — DECLARES_METHOD → AreaOfEffect.AreaOfEffect._showMarker (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect — DECLARES_METHOD → AreaOfEffect.AreaOfEffect.onEnterWorld (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect — DECLARES_METHOD → AreaOfEffect.AreaOfEffect.onLeaveWorld (Runtime class dictionary)
- AreaOfEffect.AreaOfEffect — DECLARES_PROPERTY → AreaOfEffect.AreaOfEffect._adjustedDelay (Runtime property descriptor)
- AreaOfEffect.AreaOfEffect — DECLARES_PROPERTY → AreaOfEffect.AreaOfEffect._direction (Runtime property descriptor)
- AreaOfEffect.AreaOfEffect — DECLARES_PROPERTY → AreaOfEffect.AreaOfEffect._isMarkersManagerReady (Runtime property descriptor)
- AreaOfEffect.AreaOfEffect — DECLARES_PROPERTY → AreaOfEffect.AreaOfEffect.areaColor (Runtime property descriptor)
- AreaOfEffect.AreaOfEffect — INHERITS → AreaOfEffect.EffectRunner (Runtime class __bases__)
- AreaOfEffect.AreaOfEffect — INHERITS → BigWorld.Entity (Runtime class __bases__)
- AreaOfEffect.AreaShow — INHERITS → __builtin__.object (Runtime class __bases__)
- AreaOfEffect.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- AreaOfEffect.EffectRunner — DECLARES_METHOD → AreaOfEffect.EffectRunner._play (Runtime class dictionary)
- AreaOfEffect.EffectRunner — DECLARES_METHOD → AreaOfEffect.EffectRunner.playEffect (Runtime class dictionary)
- AreaOfEffect.EffectRunner — DECLARES_METHOD → AreaOfEffect.EffectRunner.prerequisites (Runtime class dictionary)
- AreaOfEffect.EffectRunner — DECLARES_PROPERTY → AreaOfEffect.EffectRunner.areaColor (Runtime property descriptor)
- AreaOfEffect.EffectRunner — INHERITS → __builtin__.object (Runtime class __bases__)
- AreaOfEffect.GRAPHICS — DECLARES_METHOD → AreaOfEffect.GRAPHICS.getColorSettings (Runtime class dictionary)
- AreaOfEffect.GRAPHICS — DECLARES_METHOD → AreaOfEffect.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- AreaOfEffect.GRAPHICS — DECLARES_METHOD → AreaOfEffect.GRAPHICS.getScreenConstants (Runtime class dictionary)
- AreaOfEffect.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.exit (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.start (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.stop (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_METHOD → AreaOfEffect.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AreaOfEffect.IBattleSessionProvider — DECLARES_PROPERTY → AreaOfEffect.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AreaOfEffect.IBattleSessionProvider — DECLARES_PROPERTY → AreaOfEffect.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AreaOfEffect.IBattleSessionProvider — DECLARES_PROPERTY → AreaOfEffect.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AreaOfEffect.IBattleSessionProvider — DECLARES_PROPERTY → AreaOfEffect.IBattleSessionProvider.invitations (Runtime property descriptor)
- AreaOfEffect.IBattleSessionProvider — DECLARES_PROPERTY → AreaOfEffect.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AreaOfEffect.IBattleSessionProvider — DECLARES_PROPERTY → AreaOfEffect.IBattleSessionProvider.shared (Runtime property descriptor)
- AreaOfEffect.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.applySetting (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.applySettings (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.applyStorages (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.clear (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.clearStorages (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.confirmChanges (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.fini (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.getSetting (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.init (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.packSettings (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.previewSetting (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.revertSettings (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_METHOD → AreaOfEffect.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AreaOfEffect.ISettingsCore — DECLARES_PROPERTY → AreaOfEffect.ISettingsCore.interfaceScale (Runtime property descriptor)
- AreaOfEffect.ISettingsCore — DECLARES_PROPERTY → AreaOfEffect.ISettingsCore.isReady (Runtime property descriptor)
- AreaOfEffect.ISettingsCore — DECLARES_PROPERTY → AreaOfEffect.ISettingsCore.options (Runtime property descriptor)
- AreaOfEffect.ISettingsCore — DECLARES_PROPERTY → AreaOfEffect.ISettingsCore.serverSettings (Runtime property descriptor)
- AreaOfEffect.ISettingsCore — DECLARES_PROPERTY → AreaOfEffect.ISettingsCore.storages (Runtime property descriptor)
- AreaOfEffect.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- AreaOfEffect.List — INHERITS → __builtin__.list (Runtime class __bases__)
- AreaOfEffect.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- AreaOfEffect.MarkersManagerEvent — DECLARES_METHOD → AreaOfEffect.MarkersManagerEvent.getMarkersManager (Runtime class dictionary)
- AreaOfEffect.MarkersManagerEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- AreaOfEffect.OrderTypes — DECLARES_METHOD → AreaOfEffect.OrderTypes.values (Runtime class dictionary)
- AreaOfEffect.OrderTypes — INHERITS → __builtin__.str (Runtime class __bases__)
- AreaOfEffect.OrderTypes — INHERITS → enum.Enum (Runtime class __bases__)
- AreaOfEffect.SequenceIDGenerator — DECLARES_METHOD → AreaOfEffect.SequenceIDGenerator.clear (Runtime class dictionary)
- AreaOfEffect.SequenceIDGenerator — DECLARES_METHOD → AreaOfEffect.SequenceIDGenerator.max (Runtime class dictionary)
- AreaOfEffect.SequenceIDGenerator — DECLARES_METHOD → AreaOfEffect.SequenceIDGenerator.next (Runtime class dictionary)
- AreaOfEffect.SequenceIDGenerator — DECLARES_PROPERTY → AreaOfEffect.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- AreaOfEffect.SequenceIDGenerator — DECLARES_PROPERTY → AreaOfEffect.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- AreaOfEffect.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- AreaOfEffect.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- AreaOfEffect.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- AreaOfEffect — IMPORTS → AnimationSequence (Runtime module namespace reference)
- AreaOfEffect — IMPORTS → BigWorld (Runtime module namespace reference)
- AreaOfEffect — IMPORTS → CGF (Runtime module namespace reference)
- AreaOfEffect — IMPORTS → CombatSelectedArea (Runtime module namespace reference)
- AreaOfEffect — IMPORTS → Math (Runtime module namespace reference)
- AreaOfEffect — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- AreaOfEffect — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AreaOfEffect — IMPORTS → items.vehicles (Runtime module namespace reference)
- AreaOfEffect — IMPORTS → math (Runtime module namespace reference)
- AreaOfEffect — IMPORTS → math_utils (Runtime module namespace reference)
- AreaOfEffect — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:20Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 113 relationships.
