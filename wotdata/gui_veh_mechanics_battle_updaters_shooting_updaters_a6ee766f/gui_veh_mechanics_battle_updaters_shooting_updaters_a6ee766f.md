# gui.veh_mechanics.battle.updaters.shooting_updaters runtime API

- Module: gui.veh_mechanics.battle.updaters.shooting_updaters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:28Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### gui.veh_mechanics.battle.updaters.shooting_updaters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IBattleSessionProvider", 
    "IShootingReactionsView", 
    "ShootingReactionsUpdater", 
    "VehiclePassengerInfoWatcher", 
    "ViewUpdater", 
    "absolute_import", 
    "dependency", 
    "hasVehiclePassengerCtrl", 
    "typing"
  ]
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider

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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider", 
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

### gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onDiscreteShotsDone"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView.onDiscreteShotsDone

- Kind: method
- Signature: (self, gunInstallationSlot, isCurrentVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunInstallationSlot", 
      "isCurrentVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/shooting_updaters.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ShootingReactionsUpdater__onDiscreteShotsDone", 
    "_ShootingReactionsUpdater__sessionProvider", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater._ShootingReactionsUpdater__onDiscreteShotsDone

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/shooting_updaters.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/shooting_updaters.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehiclePassengerCtrl", 
    "getVehiclePassengerCurrentVehicleID", 
    "startVehiclePassengerLateListening", 
    "startVehiclePassengerListening", 
    "stopVehiclePassengerListening"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher"
  ]
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_mixins.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.startVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.stopVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "destroy", 
    "view"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
  ]
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/updaters_common.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater"
}

### gui.veh_mechanics.battle.updaters.shooting_updaters.hasVehiclePassengerCtrl

- Kind: function
- Signature: (ctrlName=passengerCtrl, defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctrlName", 
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "passengerCtrl", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 11, 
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

- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.start (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView.onDiscreteShotsDone (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.IShootingReactionsView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater._ShootingReactionsUpdater__onDiscreteShotsDone (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ShootingReactionsUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.startVehiclePassengerListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher.stopVehiclePassengerListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.VehiclePassengerInfoWatcher — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater.view (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters.ViewUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.shooting_updaters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.shooting_updaters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:28Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 55 relationships.
