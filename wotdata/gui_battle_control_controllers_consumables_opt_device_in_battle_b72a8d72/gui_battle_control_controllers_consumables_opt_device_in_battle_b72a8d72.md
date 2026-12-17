# gui.battle_control.controllers.consumables.opt_device_in_battle runtime API

- Module: gui.battle_control.controllers.consumables.opt_device_in_battle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:11Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.consumables.opt_device_in_battle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BattleReplay", 
    "DevicesSound", 
    "IBattleSessionProvider", 
    "ImprovedConfiguration", 
    "OPT_DEVICE_USED", 
    "OptDeviceInBattle", 
    "R", 
    "ResurrectionOptDeviceInBattle", 
    "SoundGroups", 
    "StillStillOptDeviceInBattle", 
    "StillVehicleOptionalDevice", 
    "VEHICLE_DEVICE_INDICES", 
    "_getDescriptor", 
    "absolute_import", 
    "backport", 
    "createOptDeviceInBattle", 
    "dependency", 
    "functools", 
    "nations", 
    "skipOnRewind", 
    "text_styles", 
    "vehicles"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ARENA_PERIOD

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

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound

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

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.arenaPeriodChange

- Kind: method
- Signature: (cls, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.playResurrectionSound

- Kind: method
- Signature: (cls, resurrectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.playSound

- Kind: method
- Signature: (cls, deviceID, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.setEnabled

- Kind: method
- Signature: (cls, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider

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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_readConfig", 
    "ammoBayReduceFineFactor", 
    "engineReduceFineFactor", 
    "extraName"
  ], 
  "bases": [
    "items.artefacts.StaticOptionalDevice"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration.extraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OPT_DEVICE_USED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "apply", 
    "deviceID", 
    "getBattleStatus", 
    "getDescriptor", 
    "getIntCD", 
    "getStatus", 
    "isNeedGlow", 
    "isUsed", 
    "sessionProvider", 
    "updateStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.apply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.deviceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getBattleStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.isNeedGlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.isUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.updateStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getModules", 
    "apply", 
    "getBattleStatus", 
    "getStatus", 
    "isNeedGlow", 
    "isResurrectionDeviceEnable", 
    "isUsed"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle._getModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.apply

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.getBattleStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isNeedGlow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isResurrectionDeviceEnable

- Kind: method
- Signature: (self, deviceName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deviceName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "apply"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle.apply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_checkAspect", 
    "_readConfig", 
    "activateWhenStillSec", 
    "transformFactors", 
    "updateFactorsDictWithTransformed", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "items.artefacts.StaticOptionalDevice"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice._checkAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aspect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.transformFactors

- Kind: method
- Signature: (self, level, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "level", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.updateFactorsDictWithTransformed

- Kind: method
- Signature: (self, factorsDict, transformedFactors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "factorsDict", 
      "transformedFactors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDescr", 
      "factors", 
      "aspect"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle._getDescriptor

- Kind: function
- Signature: (deviceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "deviceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.createOptDeviceInBattle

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

### gui.battle_control.controllers.consumables.opt_device_in_battle.skipOnRewind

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
    "filename": "scripts/client/gui/battle_control/controllers/consumables/opt_device_in_battle.py", 
    "first_line": 24, 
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

- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.arenaPeriodChange (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.playResurrectionSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.playSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.setEnabled (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration._readConfig (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration.extraName (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration — INHERITS → items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.apply (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getBattleStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getDescriptor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getIntCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.isNeedGlow (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.isUsed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.updateStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.deviceID (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle._getModules (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.apply (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.getBattleStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.getStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isNeedGlow (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isResurrectionDeviceEnable (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isUsed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — INHERITS → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle.apply (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle — INHERITS → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice._checkAspect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice._readConfig (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.transformFactors (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.updateFactorsDictWithTransformed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice — INHERITS → items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → functools (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:11Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 78 relationships.
