# MapsTrainingStorageComponent runtime API

- Module: MapsTrainingStorageComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:43Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### MapsTrainingStorageComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BigWorld", 
    "IBattleSessionProvider", 
    "MapsTrainingStorageComponent", 
    "VEHICLE_CLASSES_ORDER", 
    "absolute_import", 
    "dependency"
  ]
}

### MapsTrainingStorageComponent.IBattleSessionProvider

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

### MapsTrainingStorageComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

### MapsTrainingStorageComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

### MapsTrainingStorageComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

### MapsTrainingStorageComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

### MapsTrainingStorageComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

### MapsTrainingStorageComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider"
}

### MapsTrainingStorageComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.IBattleSessionProvider", 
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

### MapsTrainingStorageComponent.MapsTrainingStorageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getGlobalGoal", 
    "sessionProvider", 
    "set_globalGoals", 
    "set_localGoal"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### MapsTrainingStorageComponent.MapsTrainingStorageComponent.getGlobalGoal

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.MapsTrainingStorageComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/MapsTrainingStorageComponent.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### MapsTrainingStorageComponent.MapsTrainingStorageComponent.set_globalGoals

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.MapsTrainingStorageComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/MapsTrainingStorageComponent.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### MapsTrainingStorageComponent.MapsTrainingStorageComponent.set_localGoal

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapsTrainingStorageComponent.MapsTrainingStorageComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/MapsTrainingStorageComponent.py", 
    "first_line": 21, 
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

- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.start (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_METHOD → MapsTrainingStorageComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_PROPERTY → MapsTrainingStorageComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_PROPERTY → MapsTrainingStorageComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_PROPERTY → MapsTrainingStorageComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_PROPERTY → MapsTrainingStorageComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_PROPERTY → MapsTrainingStorageComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- MapsTrainingStorageComponent.IBattleSessionProvider — DECLARES_PROPERTY → MapsTrainingStorageComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- MapsTrainingStorageComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- MapsTrainingStorageComponent.MapsTrainingStorageComponent — DECLARES_METHOD → MapsTrainingStorageComponent.MapsTrainingStorageComponent.getGlobalGoal (Runtime class dictionary)
- MapsTrainingStorageComponent.MapsTrainingStorageComponent — DECLARES_METHOD → MapsTrainingStorageComponent.MapsTrainingStorageComponent.set_globalGoals (Runtime class dictionary)
- MapsTrainingStorageComponent.MapsTrainingStorageComponent — DECLARES_METHOD → MapsTrainingStorageComponent.MapsTrainingStorageComponent.set_localGoal (Runtime class dictionary)
- MapsTrainingStorageComponent.MapsTrainingStorageComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- MapsTrainingStorageComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- MapsTrainingStorageComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:43Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 42 relationships.
