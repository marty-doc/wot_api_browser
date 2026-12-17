# gui.battle_control.controllers.consumables.opt_devices_ctrl runtime API

- Module: gui.battle_control.controllers.consumables.opt_devices_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:12Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.consumables.opt_devices_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "DevicesSound", 
    "Event", 
    "IBattleController", 
    "OptDeviceSoundController", 
    "OptionalDevicesController", 
    "absolute_import", 
    "createOptDeviceInBattle", 
    "g_playerEvents", 
    "lmap", 
    "vehicle_getter", 
    "vehicles"
  ]
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_DevicesSound__camoNetEvents", 
    "_DevicesSound__enabled", 
    "_DevicesSound__eventsMap", 
    "_DevicesSound__resurrectionEventsMap", 
    "_DevicesSound__stereoEvents", 
    "arenaPeriodChange", 
    "playResurrectionSound", 
    "playSound", 
    "setEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound.arenaPeriodChange

- Kind: method
- Signature: (cls, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound.playResurrectionSound

- Kind: method
- Signature: (cls, resurrectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "resurrectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound.playSound

- Kind: method
- Signature: (cls, deviceID, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "deviceID", 
      "isOn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound.setEnabled

- Kind: method
- Signature: (cls, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_OptDeviceSoundController__playStopSoundEvents", 
    "_OptDeviceSoundController__playerOptDevices", 
    "_OptDeviceSoundController__radioCommunicationHelper", 
    "_OptDeviceSoundController__schedulerToolbox", 
    "_OptDeviceSoundController__stopSoundEvents", 
    "_OptDeviceSoundController__updateDeviceState", 
    "_OptDeviceSoundController__updateRepairingDevice", 
    "_OptDeviceSoundController__vehicleStateUpdatedHandlers", 
    "clear", 
    "initDevices", 
    "needGunRammerEffect", 
    "onVehicleDetected", 
    "playEnemySightedEffect", 
    "playLightbulbEffect", 
    "startVehicleVisual", 
    "vehicleStateUpdated"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController._OptDeviceSoundController__playStopSoundEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController._OptDeviceSoundController__updateDeviceState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "deviceName", 
      "deviceState", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController._OptDeviceSoundController__updateRepairingDevice

- Kind: method
- Signature: (self, deviceName, progress, secondsLeft, isLimited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "deviceName", 
      "progress", 
      "secondsLeft", 
      "isLimited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.initDevices

- Kind: method
- Signature: (self, devices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "devices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.needGunRammerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.onVehicleDetected

- Kind: method
- Signature: (self, feedback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feedback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.playEnemySightedEffect

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.playLightbulbEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.startVehicleVisual

- Kind: method
- Signature: (self, vProxy, isImmediate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.vehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_OptionalDevicesController__eManager", 
    "_OptionalDevicesController__invalidateOptionalDevices", 
    "_OptionalDevicesController__onBattleSessionStart", 
    "_OptionalDevicesController__onBattleSessionStop", 
    "_OptionalDevicesController__onVehicleChanged", 
    "_OptionalDevicesController__onVehicleInfoUpdated", 
    "_OptionalDevicesController__onVehicleStateUpdated", 
    "_OptionalDevicesController__optionalDevices", 
    "_OptionalDevicesController__optionalDevicesInDescriptor", 
    "_OptionalDevicesController__order", 
    "_OptionalDevicesController__sessionProvider", 
    "_OptionalDevicesController__soundManager", 
    "_createSoundManager", 
    "_onArenaPeriodChange", 
    "clear", 
    "getControllerID", 
    "getOptDeviceInBattle", 
    "getOrderedOptionalDevicesLayout", 
    "isOptionalDeviceOn", 
    "isOptionalDeviceOnByCD", 
    "onDescriptorDevicesChanged", 
    "onOptionalDeviceAdded", 
    "onOptionalDeviceUpdated", 
    "onOptionalDevicesCleared", 
    "reset", 
    "setOptionalDevice", 
    "soundManager", 
    "startControl", 
    "startVehicleVisual", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._OptionalDevicesController__invalidateOptionalDevices

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._OptionalDevicesController__onBattleSessionStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._OptionalDevicesController__onBattleSessionStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._OptionalDevicesController__onVehicleChanged

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._OptionalDevicesController__onVehicleInfoUpdated

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._OptionalDevicesController__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._createSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._onArenaPeriodChange

- Kind: method
- Signature: (self, period, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.getOptDeviceInBattle

- Kind: method
- Signature: (self, deviceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deviceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.getOrderedOptionalDevicesLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.isOptionalDeviceOn

- Kind: method
- Signature: (self, deviceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deviceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.isOptionalDeviceOnByCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.setOptionalDevice

- Kind: method
- Signature: (self, deviceID, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deviceID", 
      "isOn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.soundManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController"
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.startVehicleVisual

- Kind: method
- Signature: (self, vProxy, isImmediate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_devices_ctrl.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.createOptDeviceInBattle

- Kind: function
- Signature: (deviceID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "deviceID", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.battle_control.controllers.consumables.opt_devices_ctrl.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.consumables.opt_devices_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound.arenaPeriodChange (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound.playResurrectionSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound.playSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound.setEnabled (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.DevicesSound — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController._OptDeviceSoundController__playStopSoundEvents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController._OptDeviceSoundController__updateDeviceState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController._OptDeviceSoundController__updateRepairingDevice (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.initDevices (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.needGunRammerEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.onVehicleDetected (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.playEnemySightedEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.playLightbulbEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController.vehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptDeviceSoundController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._OptionalDevicesController__invalidateOptionalDevices (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._OptionalDevicesController__onBattleSessionStart (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._OptionalDevicesController__onBattleSessionStop (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._OptionalDevicesController__onVehicleChanged (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._OptionalDevicesController__onVehicleInfoUpdated (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._OptionalDevicesController__onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._createSoundManager (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController._onArenaPeriodChange (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.getOptDeviceInBattle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.getOrderedOptionalDevicesLayout (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.isOptionalDeviceOn (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.isOptionalDeviceOnByCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.reset (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.setOptionalDevice (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController.soundManager (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_devices_ctrl.OptionalDevicesController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_devices_ctrl — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.controllers.consumables.opt_devices_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_devices_ctrl — IMPORTS → gui.battle_control.vehicle_getter (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_devices_ctrl — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:12Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 47 relationships.
