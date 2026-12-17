# AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control runtime API

- Module: AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:55Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AUTO_SHOOT_DEV_KEYS", 
    "AutoShootDevCommand", 
    "DevAutoShootGunControl", 
    "IBattleSessionProvider", 
    "InputHandlerCommand", 
    "Keys", 
    "absolute_import", 
    "createAutoShootGunControl", 
    "dependency"
  ]
}

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.AUTO_SHOOT_DEV_KEYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.AutoShootDevCommand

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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DevAutoShootGunControl__handleDevKeyEvent", 
    "_DevAutoShootGunControl__sessionProvider", 
    "_KEY_TO_COMMAND_MAP", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl._DevAutoShootGunControl__handleDevKeyEvent

- Kind: method
- Signature: (self, isDown, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isDown", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/mechanic_controls/auto_shoot_gun_control.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl", 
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
    "filename": "scripts/client/AvatarInputHandler/commands/mechanic_controls/auto_shoot_gun_control.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider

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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.InputHandlerCommand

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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.InputHandlerCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.InputHandlerCommand", 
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

### AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.createAutoShootGunControl

- Kind: function
- Signature: (*_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/mechanic_controls/auto_shoot_gun_control.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.AutoShootDevCommand — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl._DevAutoShootGunControl__handleDevKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.DevAutoShootGunControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.InputHandlerCommand — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control.InputHandlerCommand — INHERITS → components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control — IMPORTS → Keys (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls.auto_shoot_gun_control — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:55Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 44 relationships.
