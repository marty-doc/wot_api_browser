# gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl runtime API

- Module: gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:03Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AUTO_SHOOT_DEV_BURST_CLAMP", 
    "AUTO_SHOOT_DEV_KEYS", 
    "AutoShootController", 
    "AutoShootControllerFactory", 
    "AutoShootDevCommand", 
    "AutoShootReplayController", 
    "BATTLE_CTRL_ID", 
    "BURST_CONFIRMATION_DELTA", 
    "BURST_VERIFYING_DELTA", 
    "BigWorld", 
    "CallbackDelayer", 
    "CommandMapping", 
    "DevAutoShootController", 
    "DevAutoShootReplayController", 
    "IAutoShootController", 
    "LOG_WARNING", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "clamp", 
    "findFirst", 
    "getPlayerVehicleMechanicComponent", 
    "isAlmostEqual", 
    "round_py2_style_int"
  ]
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AUTO_SHOOT_DEV_BURST_CLAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AUTO_SHOOT_DEV_KEYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_AutoShootController__cancelBurst", 
    "_AutoShootController__scheduledBurstConfirmation", 
    "_AutoShootController__scheduledBurstVerification", 
    "_AutoShootController__verifyBurst", 
    "_getAutoShootGunCtrl", 
    "_isShootingCmdActive", 
    "_sendBurstCancellation", 
    "_sendBurstConfirmation", 
    "getControllerID", 
    "isBurstActive", 
    "processShootCmd", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IAutoShootController", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__cancelBurst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__scheduledBurstConfirmation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__scheduledBurstVerification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__verifyBurst

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isRepeat"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._getAutoShootGunCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._isShootingCmdActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._sendBurstCancellation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._sendBurstConfirmation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.isBurstActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.processShootCmd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootControllerFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_AUTO_SHOOT_CONTROLLERS_MAP", 
    "createAutoShootController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootControllerFactory.createAutoShootController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootControllerFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootDevCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLAMP_BURST", 
    "RATE_DOWN", 
    "RATE_SPEED_DOWN", 
    "RATE_SPEED_UP", 
    "RATE_UP", 
    "RESET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootReplayController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "processShootCmd"
  ], 
  "bases": [
    "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
  ]
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootReplayController.processShootCmd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootReplayController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.BURST_CONFIRMATION_DELTA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.BURST_VERIFYING_DELTA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_DevAutoShootController__decreaseRate", 
    "_DevAutoShootController__decreaseRateSpeed", 
    "_DevAutoShootController__increaseRate", 
    "_DevAutoShootController__increaseRateSpeed", 
    "_DevAutoShootController__resetParams", 
    "_DevAutoShootController__tickRate", 
    "_DevAutoShootController__toggleBurstClamping", 
    "_DevAutoShootController__updateDesiredRate", 
    "_DevAutoShootController__updateRateSpeed", 
    "_DevAutoShootController__updateServerRate", 
    "_MAX_RATE", 
    "_MAX_RATE_SPEED", 
    "_MIN_RATE", 
    "_MIN_RATE_SPEED", 
    "_RATES_SEQUENCE", 
    "_RATE_SPEEDS_SEQUENCE", 
    "_RATE_UPDATE_INTERVAL", 
    "_isShootingCmdActive", 
    "_sendBurstCancellation", 
    "_sendBurstConfirmation", 
    "_tickRateCallback", 
    "processAutoShootDevCmd", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController"
  ]
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__decreaseRate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__decreaseRateSpeed

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__increaseRate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__increaseRateSpeed

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__resetParams

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__tickRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__toggleBurstClamping

- Kind: method
- Signature: (self, *_, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__updateDesiredRate

- Kind: method
- Signature: (self, desiredRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "desiredRate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__updateRateSpeed

- Kind: method
- Signature: (self, desiredRateSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "desiredRateSpeed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__updateServerRate

- Kind: method
- Signature: (self, requestedRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestedRate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._isShootingCmdActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._sendBurstCancellation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._sendBurstConfirmation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._tickRateCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController.processAutoShootDevCmd

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_tickRateCallback", 
    "processAutoShootDevCmd", 
    "processShootCmd"
  ], 
  "bases": [
    "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController"
  ]
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController._tickRateCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController.processAutoShootDevCmd

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController.processShootCmd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/auto_shoot_guns/auto_shoot_ctrl.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isBurstActive", 
    "processShootCmd", 
    "startControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController.isBurstActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController.processShootCmd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.LOG_WARNING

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

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.VehicleMechanicKeys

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

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.clamp

- Kind: function
- Signature: (minVal, maxVal, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "minVal", 
      "maxVal", 
      "val"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.getPlayerVehicleMechanicComponent

- Kind: function
- Signature: (mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.isAlmostEqual

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "first", 
      "second", 
      "epsilon"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0004"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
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

- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootControllerFactory — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootControllerFactory.createAutoShootController (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootControllerFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__cancelBurst (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__scheduledBurstConfirmation (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__scheduledBurstVerification (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._AutoShootController__verifyBurst (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._getAutoShootGunCtrl (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._isShootingCmdActive (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._sendBurstCancellation (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController._sendBurstConfirmation (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.isBurstActive (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.processShootCmd (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — INHERITS → gui.battle_control.arena_info.interfaces.IAutoShootController (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootDevCommand — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootReplayController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootReplayController.processShootCmd (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootReplayController — INHERITS → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__decreaseRate (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__decreaseRateSpeed (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__increaseRate (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__increaseRateSpeed (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__resetParams (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__tickRate (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__toggleBurstClamping (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__updateDesiredRate (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__updateRateSpeed (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._DevAutoShootController__updateServerRate (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._isShootingCmdActive (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._sendBurstCancellation (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._sendBurstConfirmation (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController._tickRateCallback (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController.processAutoShootDevCmd (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController — INHERITS → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.AutoShootController (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController._tickRateCallback (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController.processAutoShootDevCmd (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController.processShootCmd (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootReplayController — INHERITS → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.DevAutoShootController (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController.isBurstActive (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController.processShootCmd (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController — DECLARES_METHOD → gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.IAutoShootController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.auto_shoot_guns.auto_shoot_ctrl — IMPORTS → CommandMapping (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:03Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 56 relationships.
