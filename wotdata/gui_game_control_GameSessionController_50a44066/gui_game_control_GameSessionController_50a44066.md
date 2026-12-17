# gui.game_control.GameSessionController runtime API

- Module: gui.game_control.GameSessionController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:31Z
- Symbols: 155
- Resources: 0

## Runtime symbols

### gui.game_control.GameSessionController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "AcyclicNotifier", 
    "BattleParams", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GameSessionController", 
    "IGameSessionController", 
    "IGlobalListener", 
    "IHangarGuiController", 
    "IItemsCache", 
    "ILobbyContext", 
    "LOG_DEBUG", 
    "Notifiable", 
    "NotificationPriorityLevel", 
    "PeriodicNotifier", 
    "R", 
    "SECONDS_IN_DAY", 
    "SM_TYPE", 
    "SimpleNotifier", 
    "SystemMessages", 
    "_BAN_RESTR", 
    "_checkForNegative", 
    "_checkForThisDay", 
    "_getSevUtc", 
    "_getSvrLocal", 
    "_getSvrLocalToday", 
    "_getSvrUtcToday", 
    "absolute_import", 
    "account_shared", 
    "backport", 
    "constants", 
    "dependency", 
    "division", 
    "events", 
    "g_clientUpdateManager", 
    "g_eventBus", 
    "prbEntityProperty", 
    "sys", 
    "text_styles", 
    "time", 
    "time_utils", 
    "typing"
  ]
}

### gui.game_control.GameSessionController.AcyclicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onNotification"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.SimpleNotifier"
  ]
}

### gui.game_control.GameSessionController.AcyclicNotifier._onNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.AcyclicNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.BattleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 110, 
  "attribute_names": [
    "AIMING_TIME", 
    "ALL", 
    "AMMO_BAY_HEALTH", 
    "ARMOR_DAMAGE_FIRST", 
    "ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_FIRST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_CONE_ANGLE", 
    "ARMOR_SPALLS_DAMAGE_ABSORPTION", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_FIRST", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_LAST", 
    "ARMOR_SPALLS_IMPACT_RADIUS", 
    "AUTORELOAD_TIME", 
    "AUTO_SHOOT_DISPERSION_PER_SHOT", 
    "AUTO_SHOOT_MAX_SHOT_DISPERSION_FACTOR", 
    "BATTLE_LENGTH", 
    "BK_MAX_SPEED", 
    "BONUS_CAPS_OVERRIDES", 
    "BURST_INTERVAL", 
    "CALIBER_TO_EXPLOSION_RADIUS", 
    "CHANGE_SHELL_TYPE", 
    "CHASSIS_DECALS", 
    "CHASSIS_HEALTH", 
    "CLIP_INTERVAL", 
    "CRYSTAL_REWARDS", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DAMAGE_RANDOMIZATION", 
    "DAMAGE_RANDOMIZATION_TYPE", 
    "DESTRUCTION_EFFECT", 
    "DEVICE_DAMAGE_FIRST", 
    "DEVICE_DAMAGE_LAST", 
    "DIRT_RELEASE_RATE", 
    "DISP_FACTOR_AFTER_SHOT", 
    "DISP_FACTOR_CHASSIS_MOVEMENT", 
    "DISP_FACTOR_CHASSIS_ROTATION", 
    "DISP_FACTOR_TURRET_ROTATION", 
    "DISP_FACTOR_WHILE_GUN_DAMAGED", 
    "DIVING_DESTRUCTION_DELAY", 
    "DYNAMIC", 
    "ENGINE_FIRE_FACTOR", 
    "ENGINE_HEALTH", 
    "ENGINE_POWER", 
    "ENGINE_SOUNDS", 
    "ENV_CHASSIS_DAMAGE", 
    "ENV_HULL_DAMAGE", 
    "ENV_MODULE_DAMAGE_CHANCE", 
    "ENV_TANKMAN_DAMAGE_CHANCE", 
    "EQUIPMENT_COOLDOWN", 
    "EXHAUST_EFFECTS", 
    "FAKE_MODIFIER", 
    "FORCED_RELOAD_TIME", 
    "FUEL_TANK_HEALTH", 
    "FULL_DESTRUCTION_EFFECT", 
    "FWD_FRICTION", 
    "FW_MAX_SPEED", 
    "GOLD_RESERVE_GAINS", 
    "GRAVITY_FACTOR", 
    "GUN_EFFECTS", 
    "GUN_HEALTH", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "GUN_ROTATION_SPEED", 
    "INVISIBILITY_FACTOR_AT_SHOT", 
    "INVISIBILITY_ON_MOVE", 
    "INVISIBILITY_ON_STILL", 
    "MAX_DIRT", 
    "MODE_CREDITS_FACTOR", 
    "NORMALIZATION_ANGLE", 
    "PIERCING_POWER_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_LAST", 
    "PIERCING_POWER_RANDOMIZATION", 
    "PIERCING_POWER_RANDOMIZATION_TYPE", 
    "POSTMORTEM_OVERRIDES", 
    "RADIO_DISTANCE", 
    "RELOAD_TIME", 
    "REPAIR_SPEED", 
    "RICOCHET_ANGLE", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "ROTATION_SPEED_ON_MOVE", 
    "ROTATION_SPEED_ON_STILL", 
    "SHELL_GRAVITY", 
    "SHELL_SPEED", 
    "SHELL_STUN", 
    "SHOT_DISPERSION_RADIUS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SIDE_FRICTION", 
    "SOUND_NOTIFICATIONS", 
    "STUN_FACTOR_ENGINE_POWER", 
    "STUN_FACTOR_MAX_SPEED", 
    "STUN_FACTOR_TURRET_TRAVERSE", 
    "STUN_FACTOR_VEHICLE_ROTATION_SPEED", 
    "SURVEYING_DEVICE_HEALTH", 
    "TURRET_PRESSURE_DAMAGE", 
    "TURRET_RAMMING_DAMAGE", 
    "TURRET_ROTATION_SPEED", 
    "TURRET_ROTATOR_HEALTH", 
    "TWIN_GUN_RELOAD_TIME", 
    "VEHICLE_AOI_RADIUS", 
    "VEHICLE_HEALTH", 
    "VEHICLE_PRESSURE_DAMAGE", 
    "VEHICLE_RAMMING_DAMAGE", 
    "VISION_MAX_RADIUS", 
    "VISION_MIN_RADIUS", 
    "VISION_RADIUS", 
    "VISION_TIME", 
    "VSE_MODIFIER"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### gui.game_control.GameSessionController.EVENT_BUS_SCOPE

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

### gui.game_control.GameSessionController.GameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "NOTIFY_PERIOD", 
    "PLAY_TIME_LEFT_NOTIFY", 
    "TIME_RESERVE", 
    "_DEFAULT_TIME_KEY", 
    "_GameSessionController__clearBanCallback", 
    "_GameSessionController__getBlockTimeLeft", 
    "_GameSessionController__getClosestNewDayNotification", 
    "_GameSessionController__getClosestPremiumNotification", 
    "_GameSessionController__getClosestSessionTimeNotification", 
    "_GameSessionController__getClosestTimeTillKickNotification", 
    "_GameSessionController__getCurfewBlockTime", 
    "_GameSessionController__getLockTimeBeforeBattle", 
    "_GameSessionController__getNearestCurfew", 
    "_GameSessionController__hangarGuiCtrl", 
    "_GameSessionController__loadBanCallback", 
    "_GameSessionController__notifyClient", 
    "_GameSessionController__notifyNewDay", 
    "_GameSessionController__notifyParentControlChanged", 
    "_GameSessionController__notifyPremiumTime", 
    "_GameSessionController__notifyTimeTillKick", 
    "_GameSessionController__onAccountChanged", 
    "_GameSessionController__onBanNotifyHandler", 
    "_GameSessionController__onParentControlChanged", 
    "_GameSessionController__onPlayLimitsChanged", 
    "_GameSessionController__onRestrictionsChanged", 
    "_GameSessionController__playLimits", 
    "_GameSessionController__regionals", 
    "_QUEUE_TYPE_TO_CONFIG_TIME_KEY", 
    "_gameRestrictions", 
    "_getDailyPlayHours", 
    "_getWeeklyPlayHours", 
    "_stats", 
    "_stop", 
    "battlesCount", 
    "fini", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getPlayTimeNotify", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "init", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "itemsCache", 
    "lastBanMsg", 
    "lobbyContext", 
    "onAvatarBecomePlayer", 
    "onClientNotify", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onStrongholdDataChanged", 
    "onTimeTillBan", 
    "prbEntity", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameSessionController", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__clearBanCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getBlockTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestNewDayNotification

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestPremiumNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestSessionTimeNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestTimeTillKickNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getCurfewBlockTime

- Kind: method
- Signature: (cls, restrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "restrictions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getLockTimeBeforeBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__getNearestCurfew

- Kind: method
- Signature: (cls, restrictions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "restrictions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__loadBanCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "banTimeLeft"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyClient

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyNewDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyParentControlChanged

- Kind: method
- Signature: (self, timeLimit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLimit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyPremiumTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyTimeTillKick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__onAccountChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__onBanNotifyHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__onParentControlChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__onPlayLimitsChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__onRestrictionsChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__playLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._GameSessionController__regionals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._gameRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.GameSessionController._getDailyPlayHours

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._getWeeklyPlayHours

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController._stats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.GameSessionController._stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doNotifyInStart"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.GameSessionController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.getPlayTimeNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.GameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.GameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.GameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.GameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.GameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.GameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.GameSessionController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.onPrbEntitySwitched

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.onStrongholdDataChanged

- Kind: method
- Signature: (self, header, isFirstBattle, reserve, reserveOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.GameSessionController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "header", 
      "isFirstBattle", 
      "reserve", 
      "reserveOrder"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.GameSessionController.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.GameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.GameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.GameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.GameSessionController"
}

### gui.game_control.GameSessionController.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.GameSessionController.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

### gui.game_control.GameSessionController.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

### gui.game_control.GameSessionController.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

### gui.game_control.GameSessionController.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

### gui.game_control.GameSessionController.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

### gui.game_control.GameSessionController.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

### gui.game_control.GameSessionController.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

### gui.game_control.GameSessionController.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

### gui.game_control.GameSessionController.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

### gui.game_control.GameSessionController.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

### gui.game_control.GameSessionController.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IGameSessionController"
}

### gui.game_control.GameSessionController.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.game_control.GameSessionController.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.GameSessionController.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IHangarGuiController"
}

### gui.game_control.GameSessionController.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IHangarGuiController"
}

### gui.game_control.GameSessionController.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IHangarGuiController"
}

### gui.game_control.GameSessionController.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.game_control.GameSessionController.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IItemsCache"
}

### gui.game_control.GameSessionController.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IItemsCache"
}

### gui.game_control.GameSessionController.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.IItemsCache"
}

### gui.game_control.GameSessionController.ILobbyContext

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

### gui.game_control.GameSessionController.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

### gui.game_control.GameSessionController.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext"
}

### gui.game_control.GameSessionController.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.ILobbyContext", 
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

### gui.game_control.GameSessionController.LOG_DEBUG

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

### gui.game_control.GameSessionController.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.GameSessionController.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.GameSessionController.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.PeriodicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.game_control.GameSessionController.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.PeriodicNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.SECONDS_IN_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.GameSessionController.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.game_control.GameSessionController.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GameSessionController.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController._BAN_RESTR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.GameSessionController._checkForNegative

- Kind: function
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController._checkForThisDay

- Kind: function
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController._getSevUtc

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
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController._getSvrLocal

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
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController._getSvrLocalToday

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
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController._getSvrUtcToday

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
    "filename": "scripts/client/gui/game_control/GameSessionController.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GameSessionController.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.game_control.GameSessionController.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.GameSessionController.AcyclicNotifier — DECLARES_METHOD → gui.game_control.GameSessionController.AcyclicNotifier._onNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.AcyclicNotifier — INHERITS → gui.shared.utils.scheduled_notifications.SimpleNotifier (Runtime class __bases__)
- gui.game_control.GameSessionController.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- gui.game_control.GameSessionController.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__clearBanCallback (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__getBlockTimeLeft (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestNewDayNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestPremiumNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestSessionTimeNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__getClosestTimeTillKickNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__getCurfewBlockTime (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__getLockTimeBeforeBattle (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__getNearestCurfew (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__loadBanCallback (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyClient (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyNewDay (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyParentControlChanged (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyPremiumTime (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__notifyTimeTillKick (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__onAccountChanged (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__onBanNotifyHandler (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__onParentControlChanged (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__onPlayLimitsChanged (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__onRestrictionsChanged (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__playLimits (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._GameSessionController__regionals (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._getDailyPlayHours (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._getWeeklyPlayHours (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController._stop (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.fini (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.getKickAtTime (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.getPlayTimeNotify (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.init (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.onDisconnected (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.onLobbyInited (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.GameSessionController.onStrongholdDataChanged (Runtime class dictionary)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController._gameRestrictions (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController._stats (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController.battlesCount (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController.isAdult (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController.isParentControlActive (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController.lastBanMsg (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController.prbEntity (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController.sessionDuration (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.GameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.game_control.GameSessionController.GameSessionController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.GameSessionController.GameSessionController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.GameSessionController.GameSessionController — INHERITS → skeletons.gui.game_control.IGameSessionController (Runtime class __bases__)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_METHOD → gui.game_control.GameSessionController.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IGameSessionController.isAdult (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.game_control.GameSessionController.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.GameSessionController.IGlobalListener — DECLARES_METHOD → gui.game_control.GameSessionController.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.GameSessionController.IGlobalListener — DECLARES_METHOD → gui.game_control.GameSessionController.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.GameSessionController.IGlobalListener — DECLARES_METHOD → gui.game_control.GameSessionController.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.GameSessionController.IGlobalListener — DECLARES_METHOD → gui.game_control.GameSessionController.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.GameSessionController.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.GameSessionController.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.GameSessionController.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.GameSessionController.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.GameSessionController.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.GameSessionController.IHangarGuiController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.game_control.GameSessionController.IHangarGuiController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.game_control.GameSessionController.IHangarGuiController — DECLARES_PROPERTY → gui.game_control.GameSessionController.IHangarGuiController.sfController (Runtime property descriptor)
- gui.game_control.GameSessionController.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.GameSessionController.IItemsCache — DECLARES_METHOD → gui.game_control.GameSessionController.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.GameSessionController.IItemsCache — DECLARES_METHOD → gui.game_control.GameSessionController.IItemsCache.init (Runtime class dictionary)
- gui.game_control.GameSessionController.IItemsCache — DECLARES_METHOD → gui.game_control.GameSessionController.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.GameSessionController.IItemsCache — DECLARES_METHOD → gui.game_control.GameSessionController.IItemsCache.update (Runtime class dictionary)
- gui.game_control.GameSessionController.IItemsCache — DECLARES_PROPERTY → gui.game_control.GameSessionController.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.GameSessionController.IItemsCache — DECLARES_PROPERTY → gui.game_control.GameSessionController.IItemsCache.items (Runtime property descriptor)
- gui.game_control.GameSessionController.IItemsCache — DECLARES_PROPERTY → gui.game_control.GameSessionController.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.GameSessionController.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_METHOD → gui.game_control.GameSessionController.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_PROPERTY → gui.game_control.GameSessionController.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.GameSessionController.ILobbyContext — DECLARES_PROPERTY → gui.game_control.GameSessionController.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.GameSessionController.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.GameSessionController.Notifiable — DECLARES_METHOD → gui.game_control.GameSessionController.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.GameSessionController.Notifiable — DECLARES_METHOD → gui.game_control.GameSessionController.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.GameSessionController.Notifiable — DECLARES_METHOD → gui.game_control.GameSessionController.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.Notifiable — DECLARES_METHOD → gui.game_control.GameSessionController.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.Notifiable — DECLARES_METHOD → gui.game_control.GameSessionController.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.GameSessionController.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.GameSessionController.NotificationPriorityLevel — DECLARES_METHOD → gui.game_control.GameSessionController.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.game_control.GameSessionController.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.GameSessionController.PeriodicNotifier — DECLARES_METHOD → gui.game_control.GameSessionController.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.GameSessionController.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.GameSessionController.SimpleNotifier — DECLARES_METHOD → gui.game_control.GameSessionController.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.GameSessionController.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.GameSessionController.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.game_control.GameSessionController — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.GameSessionController — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.GameSessionController — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.GameSessionController — IMPORTS → account_shared (Runtime module namespace reference)
- gui.game_control.GameSessionController — IMPORTS → constants (Runtime module namespace reference)
- gui.game_control.GameSessionController — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.GameSessionController — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.game_control.GameSessionController — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.GameSessionController — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.game_control.GameSessionController — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.GameSessionController — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.game_control.GameSessionController — IMPORTS → sys (Runtime module namespace reference)
- gui.game_control.GameSessionController — IMPORTS → time (Runtime module namespace reference)
- gui.game_control.GameSessionController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:31Z | runtime_introspection | Read-only REPL inventory: 155 symbols and 164 relationships.
