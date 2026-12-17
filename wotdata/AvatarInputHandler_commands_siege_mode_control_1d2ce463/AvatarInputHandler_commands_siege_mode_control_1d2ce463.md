# AvatarInputHandler.commands.siege_mode_control runtime API

- Module: AvatarInputHandler.commands.siege_mode_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:58Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### AvatarInputHandler.commands.siege_mode_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "InputHandlerCommand", 
    "SiegeModeControl", 
    "VEHICLE_SETTING", 
    "VEHICLE_SIEGE_STATE", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "dependency", 
    "getPlayerVehicleMechanicComponent", 
    "playTriggerSound", 
    "playUnavailableSound", 
    "ref"
  ]
}

### AvatarInputHandler.commands.siege_mode_control.ARENA_PERIOD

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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider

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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.siege_mode_control.InputHandlerCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### AvatarInputHandler.commands.siege_mode_control.InputHandlerCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.InputHandlerCommand", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/input_handler_command.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.siege_mode_control.SiegeModeControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SiegeModeControl__CANT_SWITCH_ERRORS", 
    "_SiegeModeControl__onSiegeStateChanged", 
    "_SiegeModeControl__sessionProvider", 
    "_SiegeModeControl__switchSiegeMode", 
    "destroy", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.commands.siege_mode_control.SiegeModeControl._SiegeModeControl__onSiegeStateChanged

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.SiegeModeControl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newState", 
      "timeToNextMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/siege_mode_control.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.siege_mode_control.SiegeModeControl._SiegeModeControl__switchSiegeMode

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.SiegeModeControl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/siege_mode_control.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.siege_mode_control.SiegeModeControl.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.SiegeModeControl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/siege_mode_control.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.siege_mode_control.SiegeModeControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.SiegeModeControl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/siege_mode_control.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.siege_mode_control.VEHICLE_SETTING

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVATE_EQUIPMENT", 
    "AUTOROTATION_ENABLED", 
    "CURRENT_SHELLS", 
    "NEXT_SHELLS", 
    "RELOAD_PARTIAL_CLIP", 
    "RESET_FULL_CLIP", 
    "SIEGE_MODE_ENABLED"
  ], 
  "bases": []
}

### AvatarInputHandler.commands.siege_mode_control.VEHICLE_SIEGE_STATE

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

### AvatarInputHandler.commands.siege_mode_control.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.VEHICLE_SIEGE_STATE", 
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

### AvatarInputHandler.commands.siege_mode_control.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.VEHICLE_SIEGE_STATE", 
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

### AvatarInputHandler.commands.siege_mode_control.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.siege_mode_control.VEHICLE_SIEGE_STATE", 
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

### AvatarInputHandler.commands.siege_mode_control.VehicleMechanicKeys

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

### AvatarInputHandler.commands.siege_mode_control.getPlayerVehicleMechanicComponent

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

### AvatarInputHandler.commands.siege_mode_control.playTriggerSound

- Kind: function
- Signature: (soundStateChange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "soundStateChange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.siege_mode_control.playUnavailableSound

- Kind: function
- Signature: (soundStateChange)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "soundStateChange"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.siege_mode_control.ref

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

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

- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.commands.siege_mode_control.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.siege_mode_control.InputHandlerCommand — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.InputHandlerCommand — INHERITS → components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.siege_mode_control.SiegeModeControl — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.SiegeModeControl._SiegeModeControl__onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.SiegeModeControl — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.SiegeModeControl._SiegeModeControl__switchSiegeMode (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.SiegeModeControl — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.SiegeModeControl.destroy (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.SiegeModeControl — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.SiegeModeControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.SiegeModeControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.siege_mode_control.VEHICLE_SIEGE_STATE — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.VEHICLE_SIEGE_STATE — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.VEHICLE_SIEGE_STATE — DECLARES_METHOD → AvatarInputHandler.commands.siege_mode_control.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- AvatarInputHandler.commands.siege_mode_control.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.siege_mode_control.ref — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.siege_mode_control — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.commands.siege_mode_control — IMPORTS → CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.commands.siege_mode_control — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:58Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 51 relationships.
