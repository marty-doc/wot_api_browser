# avatar_components.vehicle_removal_controller runtime API

- Module: avatar_components.vehicle_removal_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:46Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### avatar_components.vehicle_removal_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BigWorld", 
    "IBattleSessionProvider", 
    "VehicleRemovalController", 
    "absolute_import", 
    "dependency", 
    "uniprof"
  ]
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider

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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider"
}

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.IBattleSessionProvider", 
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

### avatar_components.vehicle_removal_controller.VehicleRemovalController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "removeVehicle", 
    "sessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.vehicle_removal_controller.VehicleRemovalController.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.VehicleRemovalController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/vehicle_removal_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.vehicle_removal_controller.VehicleRemovalController.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.VehicleRemovalController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/vehicle_removal_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.vehicle_removal_controller.VehicleRemovalController.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.VehicleRemovalController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/vehicle_removal_controller.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.vehicle_removal_controller.VehicleRemovalController.removeVehicle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.vehicle_removal_controller.VehicleRemovalController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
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

- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.exit (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.start (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.stop (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_METHOD → avatar_components.vehicle_removal_controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.vehicle_removal_controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.vehicle_removal_controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.vehicle_removal_controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.vehicle_removal_controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.vehicle_removal_controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — DECLARES_PROPERTY → avatar_components.vehicle_removal_controller.IBattleSessionProvider.shared (Runtime property descriptor)
- avatar_components.vehicle_removal_controller.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.vehicle_removal_controller.VehicleRemovalController — DECLARES_METHOD → avatar_components.vehicle_removal_controller.VehicleRemovalController.handleKey (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.VehicleRemovalController — DECLARES_METHOD → avatar_components.vehicle_removal_controller.VehicleRemovalController.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.VehicleRemovalController — DECLARES_METHOD → avatar_components.vehicle_removal_controller.VehicleRemovalController.onBecomePlayer (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.VehicleRemovalController — DECLARES_METHOD → avatar_components.vehicle_removal_controller.VehicleRemovalController.removeVehicle (Runtime class dictionary)
- avatar_components.vehicle_removal_controller.VehicleRemovalController — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.vehicle_removal_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- avatar_components.vehicle_removal_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- avatar_components.vehicle_removal_controller — IMPORTS → helpers.uniprof (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:46Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 44 relationships.
