# gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl runtime API

- Module: gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:00Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "CGF", 
    "DefaultAppearanceCacheController", 
    "IAppearanceCache", 
    "IAppearanceCacheController", 
    "SoftException", 
    "VehicleAppearanceCacheInfo", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "iteritems", 
    "logging", 
    "wg_async"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_DefaultAppearanceCacheController__cacheVehicle", 
    "_addListeners", 
    "_appearanceCache", 
    "_cacheAllVehicles", 
    "_cachePlayerGroupVehicles", 
    "_onPlayerGroupsUpdated", 
    "_precache", 
    "_removeListeners", 
    "_setCacheAppearanceFunc", 
    "addVehicleInfo", 
    "arenaLoadCompleted", 
    "getAppearance", 
    "getControllerID", 
    "invalidateVehiclesInfo", 
    "reloadAppearance", 
    "startControl", 
    "stopControl", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IAppearanceCacheController"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle

- Kind: method
- Signature: (self, vId, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._cacheAllVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesInfo", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._cachePlayerGroupVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesInfo", 
      "groupIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._onPlayerGroupsUpdated

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._precache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesInfo", 
      "groupIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._setCacheAppearanceFunc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "needLoad"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.reloadAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "oldStrCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleCtx", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/appearance_cache_ctrls/default_appearance_cache_ctrl.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "getAppearance", 
    "loadResources", 
    "removeAppearance", 
    "stopLoading", 
    "unloadResources"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "needLoad"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.loadResources

- Kind: method
- Signature: (self, compactDescr, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "prereqs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.removeAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "strCD"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.stopLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "strCD"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.unloadResources

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getAppearance", 
    "reloadAppearance"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "needLoad"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController.reloadAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "oldStrCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.SoftException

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

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleAppearanceCacheInfo(typeDescr, health, isCrewActive, isTurretDetached, outfitCD, forceDynAttachmentLoading, entityGameObject, respawnID)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entityGameObject", 
    "forceDynAttachmentLoading", 
    "health", 
    "isCrewActive", 
    "isTurretDetached", 
    "outfitCD", 
    "respawnID", 
    "typeDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleAppearanceCacheInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleAppearanceCacheInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo", 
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

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.entityGameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.forceDynAttachmentLoading

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.isCrewActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.outfitCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.respawnID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo"
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.wg_async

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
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

- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._DefaultAppearanceCacheController__cacheVehicle (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._addListeners (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._cacheAllVehicles (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._cachePlayerGroupVehicles (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._onPlayerGroupsUpdated (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._precache (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._removeListeners (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController._setCacheAppearanceFunc (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.addVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.arenaLoadCompleted (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.getAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.invalidateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.reloadAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController.updateVehiclesInfo (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.DefaultAppearanceCacheController — INHERITS → gui.battle_control.arena_info.interfaces.IAppearanceCacheController (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController.getAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController.reloadAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCacheController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.clear (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.getAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.loadResources (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.removeAppearance (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.stopLoading (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache.unloadResources (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.IAppearanceCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo._asdict (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo._make (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo — DECLARES_METHOD → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo._replace (Runtime class dictionary)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.entityGameObject (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.forceDynAttachmentLoading (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.health (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.isCrewActive (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.isTurretDetached (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.outfitCD (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.respawnID (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo — DECLARES_PROPERTY → gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo.typeDescr (Runtime property descriptor)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl.VehicleAppearanceCacheInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl — IMPORTS → CGF (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.appearance_cache_ctrls.default_appearance_cache_ctrl — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:00Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 47 relationships.
