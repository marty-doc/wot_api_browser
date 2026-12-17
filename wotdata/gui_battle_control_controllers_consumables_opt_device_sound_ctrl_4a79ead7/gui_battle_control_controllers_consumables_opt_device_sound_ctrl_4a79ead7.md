# gui.battle_control.controllers.consumables.opt_device_sound_ctrl runtime API

- Module: gui.battle_control.controllers.consumables.opt_device_sound_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:11Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BigWorld", 
    "Math", 
    "OptDeviceSoundController", 
    "SoundGroups", 
    "VEHICLE_VIEW_STATE", 
    "_INIT_OPT_DEVICE_EVENTS", 
    "_ImprovedRadioCommunicationEvent", 
    "_SchedulerToolboxSoundEvent", 
    "absolute_import", 
    "partial"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController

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

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController._OptDeviceSoundController__playStopSoundEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController", 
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

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController._OptDeviceSoundController__updateDeviceState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController", 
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

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController._OptDeviceSoundController__updateRepairingDevice

- Kind: method
- Signature: (self, deviceName, progress, secondsLeft, isLimited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController", 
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

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController", 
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

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.initDevices

- Kind: method
- Signature: (self, devices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController", 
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

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.needGunRammerEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController", 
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

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.onVehicleDetected

- Kind: method
- Signature: (self, feedback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController", 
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

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.playEnemySightedEffect

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController", 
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

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.playLightbulbEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController", 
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

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.startVehicleVisual

- Kind: method
- Signature: (self, vProxy, isImmediate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController", 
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

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.vehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController", 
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

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.VEHICLE_VIEW_STATE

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

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TIME_DELTA", 
    "clear", 
    "setSpotted", 
    "startVehicleVisual"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent.setSpotted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent.startVehicleVisual

- Kind: method
- Signature: (self, vProxy, isImmediate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent", 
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
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PLANNING_DELTA", 
    "_SchedulerToolboxSoundEvent__onPlay", 
    "clear", 
    "delete", 
    "isPlanned", 
    "playAfterSecond"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent._SchedulerToolboxSoundEvent__onPlay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deviceName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.delete

- Kind: method
- Signature: (self, deviceName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deviceName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.isPlanned

- Kind: method
- Signature: (self, deviceName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deviceName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.playAfterSecond

- Kind: method
- Signature: (self, deviceName, second)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deviceName", 
      "second"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_sound_ctrl.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_sound_ctrl.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController._OptDeviceSoundController__playStopSoundEvents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController._OptDeviceSoundController__updateDeviceState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController._OptDeviceSoundController__updateRepairingDevice (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.initDevices (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.needGunRammerEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.onVehicleDetected (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.playEnemySightedEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.playLightbulbEffect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController.vehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.OptDeviceSoundController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent.setSpotted (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._ImprovedRadioCommunicationEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent._SchedulerToolboxSoundEvent__onPlay (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.delete (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.isPlanned (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent.playAfterSecond (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl._SchedulerToolboxSoundEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl — IMPORTS → Math (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_sound_ctrl — IMPORTS → SoundGroups (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:11Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 27 relationships.
