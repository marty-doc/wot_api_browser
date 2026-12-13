# gui.battle_control.controllers.vehicle_state_ctrl runtime API

- Module: gui.battle_control.controllers.vehicle_state_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:14Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vehicle_state_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDataNames", 
    "DEVICE_STATE_NORMAL", 
    "Event", 
    "IBattleController", 
    "LOG_CURRENT_EXCEPTION", 
    "SoundGroups", 
    "TimeInterval", 
    "UNKNOWN_VEHICLE_ID", 
    "VEHICLE_UPDATE_INTERVAL", 
    "VEHICLE_VIEW_STATE", 
    "VEHICLE_WAINING_INTERVAL", 
    "VehicleStateController", 
    "VehicleStateReplayPlayer", 
    "VehicleStateReplayRecorder", 
    "_HealthStateHandler", 
    "_SpeedStateHandler", 
    "_StateHandler", 
    "_VehicleUpdater", 
    "absolute_import", 
    "avatar_getter", 
    "createCtrl", 
    "first", 
    "listvalues", 
    "nations", 
    "partial", 
    "weakref"
  ]
}

### gui.battle_control.controllers.vehicle_state_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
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

### gui.battle_control.controllers.vehicle_state_ctrl.CallbackDataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicle_state_ctrl.DEVICE_STATE_NORMAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.vehicle_state_ctrl.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicle_state_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.IBattleController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.IBattleController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.IBattleController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_TimeInterval__callbackID", 
    "_TimeInterval__interval", 
    "_TimeInterval__invoke", 
    "_TimeInterval__name", 
    "_TimeInterval__obj", 
    "isStarted", 
    "restart", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval._TimeInterval__invoke

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval"
}

### gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.isStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval"
}

### gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.restart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval"
}

### gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval"
}

### gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval"
}

### gui.battle_control.controllers.vehicle_state_ctrl.UNKNOWN_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VEHICLE_UPDATE_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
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

### gui.battle_control.controllers.vehicle_state_ctrl.VEHICLE_WAINING_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_VehicleStateController__cachedRepairingCallback", 
    "_setup", 
    "_waiting", 
    "getControllerID", 
    "getControllingVehicle", 
    "getControllingVehicleID", 
    "getStateValue", 
    "invalidate", 
    "isInPostmortem", 
    "movingToRespawn", 
    "notifyStateChanged", 
    "refreshObserverVehicleVisual", 
    "refreshVehicleStateValue", 
    "setPlayerVehicle", 
    "startControl", 
    "stopControl", 
    "switchToOther", 
    "switchToPostmortem"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController._VehicleStateController__cachedRepairingCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController._setup

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController._waiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getControllingVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getControllingVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getStateValue

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.invalidate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.isInPostmortem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.movingToRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.notifyStateChanged

- Kind: method
- Signature: (self, stateID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.refreshObserverVehicleVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.refreshVehicleStateValue

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.setPlayerVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.switchToOther

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.switchToPostmortem

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
  ]
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer"
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayRecorder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "invalidate"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController"
  ]
}

### gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayRecorder.invalidate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayRecorder"
}

### gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HealthStateHandler__health", 
    "_invalidate", 
    "clear"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_state_ctrl._StateHandler"
  ]
}

### gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler._invalidate

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler"
}

### gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler"
}

### gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SpeedStateHandler__isOwnVehicle", 
    "_SpeedStateHandler__maxSpeed", 
    "_SpeedStateHandler__speed", 
    "_formatSpeed", 
    "_invalidate", 
    "clear"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_state_ctrl._StateHandler"
  ]
}

### gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler._formatSpeed

- Kind: method
- Signature: (speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler"
}

### gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler._invalidate

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler"
}

### gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler"
}

### gui.battle_control.controllers.vehicle_state_ctrl._StateHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_StateHandler__updater", 
    "_invalidate", 
    "clear", 
    "handleStateChange", 
    "notifyStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicle_state_ctrl._StateHandler._invalidate

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._StateHandler"
}

### gui.battle_control.controllers.vehicle_state_ctrl._StateHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._StateHandler"
}

### gui.battle_control.controllers.vehicle_state_ctrl._StateHandler.handleStateChange

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._StateHandler"
}

### gui.battle_control.controllers.vehicle_state_ctrl._StateHandler.notifyStateChanged

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._StateHandler"
}

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_setUpHandlers", 
    "_update", 
    "clear", 
    "handleStateChange", 
    "notifyStateChanged", 
    "start", 
    "stop", 
    "switch", 
    "updateOnce"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater._setUpHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.handleStateChange

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.notifyStateChanged

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.switch

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

### gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.updateOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater"
}

### gui.battle_control.controllers.vehicle_state_ctrl.createCtrl

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.vehicle_state_ctrl.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.vehicle_state_ctrl.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.vehicle_state_ctrl.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.vehicle_state_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.CallbackDataNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval._TimeInterval__invoke (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.isStarted (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.restart (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.start (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval.stop (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.TimeInterval — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController._VehicleStateController__cachedRepairingCallback (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController._setup (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController._waiting (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getControllingVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getControllingVehicleID (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.getStateValue (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.invalidate (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.movingToRespawn (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.notifyStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.refreshObserverVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.refreshVehicleStateValue (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.switchToOther (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController.isInPostmortem (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayPlayer — INHERITS → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayRecorder — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayRecorder.invalidate (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateReplayRecorder — INHERITS → gui.battle_control.controllers.vehicle_state_ctrl.VehicleStateController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler._invalidate (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler.clear (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._HealthStateHandler — INHERITS → gui.battle_control.controllers.vehicle_state_ctrl._StateHandler (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler._formatSpeed (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler._invalidate (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler.clear (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._SpeedStateHandler — INHERITS → gui.battle_control.controllers.vehicle_state_ctrl._StateHandler (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl._StateHandler — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._StateHandler._invalidate (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._StateHandler — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._StateHandler.clear (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._StateHandler — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._StateHandler.handleStateChange (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._StateHandler — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._StateHandler.notifyStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._StateHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater._setUpHandlers (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater._update (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.clear (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.handleStateChange (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.notifyStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.start (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.stop (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.switch (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater — DECLARES_METHOD → gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater.updateOnce (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_state_ctrl._VehicleUpdater — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_state_ctrl — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_state_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_state_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_state_ctrl — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_state_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_state_ctrl — IMPORTS → nations (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_state_ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:14Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 67 relationships.
