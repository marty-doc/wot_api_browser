# AvatarInputHandler.player_notifications.siege_mode.sound_notifications runtime API

- Module: AvatarInputHandler.player_notifications.siege_mode.sound_notifications
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:16Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "Component", 
    "DEVICE_STATE_DESTROYED", 
    "IBattleSessionProvider", 
    "PillboxSiegeSoundNotifications", 
    "SiegeModeNotificationsBase", 
    "SiegeModeSoundNotifications", 
    "SiegeStates", 
    "SoundGroups", 
    "SoundNotifications", 
    "TurboshaftModeSoundNotifications", 
    "TwinGunModeSoundNotifications", 
    "VEHICLE_SIEGE_STATE", 
    "VEHICLE_VIEW_STATE", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "playTriggerSound", 
    "playUnavailableSound", 
    "viewvalues"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.DEVICE_STATE_DESTROYED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider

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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider"
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.PillboxSiegeSoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_PILLBOX_COMPONENT_NAME", 
    "onSiegeStateChanged"
  ], 
  "bases": [
    "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.PillboxSiegeSoundNotifications.onSiegeStateChanged

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.PillboxSiegeSoundNotifications", 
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
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_MODE_TYPE", 
    "getModeType", 
    "start", 
    "stop", 
    "vehicleID"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.getModeType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.vehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_MODE_TYPE", 
    "_SiegeModeSoundNotifications__clear", 
    "_SiegeModeSoundNotifications__onSiegeTimer", 
    "destroy", 
    "onSiegeStateChanged", 
    "stop"
  ], 
  "bases": [
    "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications._SiegeModeSoundNotifications__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications._SiegeModeSoundNotifications__onSiegeTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications.onSiegeStateChanged

- Kind: method
- Signature: (self, vehicleID, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications", 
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
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PAUSED", 
    "STARTED", 
    "STOPPED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "MOVEMENT_LIMITED_OFF", 
    "MOVEMENT_LIMITED_ON", 
    "START_TO_BASE_MODE", 
    "START_TO_SIEGE_MODE", 
    "TRANSITION_TIMER", 
    "TWIN_GUN_SWITCH_START", 
    "TWIN_GUN_SWITCH_STOP", 
    "UI_TURBINE_MODE_OFF", 
    "UI_TURBINE_MODE_OFF_STOP", 
    "UI_TURBINE_MODE_ON", 
    "UI_TURBINE_MODE_ON_STOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MODE_TYPE", 
    "destroy", 
    "onSiegeStateChanged"
  ], 
  "bases": [
    "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications.onSiegeStateChanged

- Kind: method
- Signature: (self, vehicleID, newState, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newState", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_MODE_TYPE", 
    "_TwinGunModeSoundNotifications__DEVICE", 
    "_TwinGunModeSoundNotifications__clear", 
    "_TwinGunModeSoundNotifications__isSwitchingStarted", 
    "_TwinGunModeSoundNotifications__isValidDevice", 
    "_TwinGunModeSoundNotifications__onVehicleStateUpdated", 
    "_TwinGunModeSoundNotifications__playGunDestroyedSound", 
    "_TwinGunModeSoundNotifications__sessionProvider", 
    "_TwinGunModeSoundNotifications__stopSound", 
    "_TwinGunModeSoundNotifications__updateDeviceState", 
    "_TwinGunModeSoundNotifications__updateRepairingDevice", 
    "destroy", 
    "onSiegeStateChanged", 
    "start", 
    "stop"
  ], 
  "bases": [
    "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase"
  ]
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isSwitchingStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isValidDevice

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__playGunDestroyedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__stopSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateDeviceState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateRepairingDevice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.onSiegeStateChanged

- Kind: method
- Signature: (self, vehicleID, newState, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newState", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/player_notifications/siege_mode/sound_notifications.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE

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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE", 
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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_VIEW_STATE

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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.playTriggerSound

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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.playUnavailableSound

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

### AvatarInputHandler.player_notifications.siege_mode.sound_notifications.viewvalues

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

- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component.activate (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component.deactivate (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.Component — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.PillboxSiegeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.PillboxSiegeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.PillboxSiegeSoundNotifications — INHERITS → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.getModeType (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.start (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase — DECLARES_PROPERTY → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase.vehicleID (Runtime property descriptor)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase — INHERITS → components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications._SiegeModeSoundNotifications__clear (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications._SiegeModeSoundNotifications__onSiegeTimer (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeSoundNotifications — INHERITS → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeStates — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SoundNotifications — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TurboshaftModeSoundNotifications — INHERITS → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__clear (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isSwitchingStarted (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__isValidDevice (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__onVehicleStateUpdated (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__playGunDestroyedSound (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__stopSound (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateDeviceState (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications._TwinGunModeSoundNotifications__updateRepairingDevice (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.destroy (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.start (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications.stop (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.TwinGunModeSoundNotifications — INHERITS → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.SiegeModeNotificationsBase (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE — DECLARES_METHOD → AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications — IMPORTS → SoundGroups (Runtime module namespace reference)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- AvatarInputHandler.player_notifications.siege_mode.sound_notifications — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:16Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 79 relationships.
