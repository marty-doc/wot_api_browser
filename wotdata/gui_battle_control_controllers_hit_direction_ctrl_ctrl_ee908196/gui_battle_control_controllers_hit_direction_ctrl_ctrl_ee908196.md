# gui.battle_control.controllers.hit_direction_ctrl.ctrl runtime API

- Module: gui.battle_control.controllers.hit_direction_ctrl.ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:19Z
- Symbols: 175
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.hit_direction_ctrl.ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ArtyHitPredictionPull", 
    "BATTLE_CTRL_ID", 
    "BaseHitComponent", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "HIT_INDICATOR_MAX_ON_SCREEN", 
    "HitDamageComponent", 
    "HitDamagePull", 
    "HitData", 
    "HitDirectionController", 
    "HitDirectionControllerPlayer", 
    "HitType", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "ISettingsCore", 
    "IViewComponentsController", 
    "SimpleHitData", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "g_eventBus", 
    "logging", 
    "settings_constants", 
    "typing", 
    "viewvalues", 
    "weakref"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ArtyHitPredictionPull__angleDelta", 
    "_ArtyHitPredictionPull__hasHitNear", 
    "_ArtyHitPredictionPull__hitSounds", 
    "_ArtyHitPredictionPull__pollIsFull", 
    "_compareHits", 
    "_createPull", 
    "_hitShown", 
    "clear", 
    "hitNeedPostponed"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._ArtyHitPredictionPull__hasHitNear

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._ArtyHitPredictionPull__pollIsFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._compareHits

- Kind: method
- Signature: (self, hitData, newHitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hitData", 
      "newHitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._createPull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._hitShown

- Kind: method
- Signature: (self, hit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull.hitNeedPostponed

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent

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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.invalidateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.pull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.setUI

- Kind: method
- Signature: (self, ui, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.setVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.ui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.EVENT_BUS_SCOPE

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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HIT_INDICATOR_MAX_ON_SCREEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamageComponent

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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamageComponent.invalidateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamageComponent", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HitDamagePull__sessionProvider", 
    "_compareHits", 
    "_createPull", 
    "invalidateSettings", 
    "isValidHit", 
    "setIndicator", 
    "settingsCore"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull._compareHits

- Kind: method
- Signature: (self, hitData, newHitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hitData", 
      "newHitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull._createPull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull.invalidateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull.isValidHit

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull.setIndicator

- Kind: method
- Signature: (self, indicatorProxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicatorProxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_HitData__attackReasonID", 
    "_HitData__attackerVehClassTag", 
    "_HitData__attackerVehName", 
    "_HitData__buildFlags", 
    "_HitData__critFlags", 
    "_HitData__critsCount", 
    "_HitData__damage", 
    "_HitData__friendlyFireMode", 
    "_HitData__hitFlags", 
    "_HitData__playerVehMaxHP", 
    "extend", 
    "getAttackerVehicleClassTag", 
    "getAttackerVehicleName", 
    "getCriticalFlags", 
    "getCritsCount", 
    "getDamage", 
    "getHitFlags", 
    "getPlayerVehicleMaxHP", 
    "isAttackerAlly", 
    "isBattleAbilityConsumable", 
    "isBattleConsumables", 
    "isBlocked", 
    "isCritical", 
    "isDamage", 
    "isFriendlyFire", 
    "isHighExplosive", 
    "isNonPlayerAttackReason"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData._HitData__buildFlags

- Kind: method
- Signature: (attackerID, damage, isAlly, isBlocked, critFlags, isHighExplosive, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "attackerID", 
      "damage", 
      "isAlly", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.extend

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getAttackerVehicleClassTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getAttackerVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getCriticalFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getCritsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getHitFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getPlayerVehicleMaxHP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isAttackerAlly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isBattleAbilityConsumable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isBattleConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isCritical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isFriendlyFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isHighExplosive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isNonPlayerAttackReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_HitDirectionController__arenaDP", 
    "_HitDirectionController__callbackIDs", 
    "_HitDirectionController__clearHideCallbacks", 
    "_HitDirectionController__controllingVehicleID", 
    "_HitDirectionController__damageIndicatorAllies", 
    "_HitDirectionController__damageIndicatorCrits", 
    "_HitDirectionController__damageIndicatorExtType", 
    "_HitDirectionController__handleGUIVisibility", 
    "_HitDirectionController__isFriendlyFireMode", 
    "_HitDirectionController__isVisible", 
    "_HitDirectionController__onPostmortemKillerVision", 
    "_HitDirectionController__onSettingsChanged", 
    "_HitDirectionController__onVehicleControlling", 
    "_HitDirectionController__uiHitComponents", 
    "_hideAllHits", 
    "addArtyHitPrediction", 
    "addHit", 
    "artyHitIsPostponed", 
    "clearViewComponents", 
    "getControllerID", 
    "getHit", 
    "isVisible", 
    "lobbyContext", 
    "removeArtyHitPrediction", 
    "sessionProvider", 
    "setViewComponents", 
    "setVisible", 
    "settingsCore", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.view_components.IViewComponentsController"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__clearHideCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__handleGUIVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__isFriendlyFireMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__onPostmortemKillerVision

- Kind: method
- Signature: (self, killerVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "killerVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._hideAllHits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.addArtyHitPrediction

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "yaw"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.addHit

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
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
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.artyHitIsPostponed

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "yaw"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.getHit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "hitType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.battle_control.controllers.hit_direction_ctrl.base.HitType>"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.removeArtyHitPrediction

- Kind: method
- Signature: (self, yaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "yaw"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.setVisible

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/ctrl.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitType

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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore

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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore"
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore", 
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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clearViewComponents", 
    "getControllerID", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SimpleHitData__attackerID", 
    "_SimpleHitData__soundName", 
    "_SimpleHitData__yaw", 
    "extend", 
    "getAttackerID", 
    "getSoundName", 
    "getYaw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.extend

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.getAttackerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.getSoundName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.getYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.ctrl._logger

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

### gui.battle_control.controllers.hit_direction_ctrl.ctrl.viewvalues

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._ArtyHitPredictionPull__hasHitNear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._ArtyHitPredictionPull__pollIsFull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._compareHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._createPull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull._hitShown (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull.hitNeedPostponed (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ArtyHitPredictionPull — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.setUI (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.setVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.pull (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent.ui (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.BaseHitComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamageComponent — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamageComponent.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamageComponent — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull._compareHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull._createPull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull.isValidHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull.setIndicator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDamagePull — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData._HitData__buildFlags (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.extend (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getAttackerVehicleClassTag (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getAttackerVehicleName (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getCriticalFlags (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getCritsCount (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getDamage (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getHitFlags (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.getPlayerVehicleMaxHP (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isAttackerAlly (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isBattleAbilityConsumable (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isBattleConsumables (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isBlocked (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isCritical (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isDamage (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isFriendlyFire (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isHighExplosive (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData.isNonPlayerAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitData — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionControllerPlayer — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__clearHideCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__handleGUIVisibility (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__isFriendlyFireMode (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__onPostmortemKillerVision (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__onSettingsChanged (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._HitDirectionController__onVehicleControlling (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController._hideAllHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.addArtyHitPrediction (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.addHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.artyHitIsPostponed (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.getHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.isVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.removeArtyHitPrediction (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.setVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController — INHERITS → gui.battle_control.view_components.IViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.IViewComponentsController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.extend (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.getAttackerID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.getSoundName (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData.getYaw (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl.SimpleHitData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl — IMPORTS → typing (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:19Z | runtime_introspection | Read-only REPL inventory: 175 symbols and 178 relationships.
