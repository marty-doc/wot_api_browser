# TeamInfoPBHComponent runtime API

- Module: TeamInfoPBHComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:36Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### TeamInfoPBHComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "TeamInfoPBHComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "isPlayerAvatar", 
    "logging"
  ]
}

### TeamInfoPBHComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### TeamInfoPBHComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoPBHComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

### TeamInfoPBHComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

### TeamInfoPBHComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoPBHComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

### TeamInfoPBHComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoPBHComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoPBHComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.DynamicScriptComponent"
}

### TeamInfoPBHComponent.IBattleSessionProvider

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

### TeamInfoPBHComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider"
}

### TeamInfoPBHComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.IBattleSessionProvider", 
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

### TeamInfoPBHComponent.TeamInfoPBHComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TeamInfoPBHComponent__convertWinnerToDict", 
    "_TeamInfoPBHComponent__sessionProvider", 
    "_TeamInfoPBHComponent__updateWinnersInfo", 
    "_onAvatarReady", 
    "getInstance", 
    "set_winners"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### TeamInfoPBHComponent.TeamInfoPBHComponent._TeamInfoPBHComponent__convertWinnerToDict

- Kind: method
- Signature: (self, winner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "winner"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TeamInfoPBHComponent.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoPBHComponent.TeamInfoPBHComponent._TeamInfoPBHComponent__updateWinnersInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TeamInfoPBHComponent.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoPBHComponent.TeamInfoPBHComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TeamInfoPBHComponent.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoPBHComponent.TeamInfoPBHComponent.getInstance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TeamInfoPBHComponent.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoPBHComponent.TeamInfoPBHComponent.set_winners

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoPBHComponent.TeamInfoPBHComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TeamInfoPBHComponent.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoPBHComponent._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### TeamInfoPBHComponent.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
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

- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_METHOD → TeamInfoPBHComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_METHOD → TeamInfoPBHComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_METHOD → TeamInfoPBHComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_METHOD → TeamInfoPBHComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoPBHComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoPBHComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoPBHComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- TeamInfoPBHComponent.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoPBHComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- TeamInfoPBHComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.start (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_METHOD → TeamInfoPBHComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoPBHComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoPBHComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoPBHComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoPBHComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoPBHComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider — DECLARES_PROPERTY → TeamInfoPBHComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- TeamInfoPBHComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- TeamInfoPBHComponent.TeamInfoPBHComponent — DECLARES_METHOD → TeamInfoPBHComponent.TeamInfoPBHComponent._TeamInfoPBHComponent__convertWinnerToDict (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent — DECLARES_METHOD → TeamInfoPBHComponent.TeamInfoPBHComponent._TeamInfoPBHComponent__updateWinnersInfo (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent — DECLARES_METHOD → TeamInfoPBHComponent.TeamInfoPBHComponent._onAvatarReady (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent — DECLARES_METHOD → TeamInfoPBHComponent.TeamInfoPBHComponent.getInstance (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent — DECLARES_METHOD → TeamInfoPBHComponent.TeamInfoPBHComponent.set_winners (Runtime class dictionary)
- TeamInfoPBHComponent.TeamInfoPBHComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- TeamInfoPBHComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- TeamInfoPBHComponent — IMPORTS → BattleReplay (Runtime module namespace reference)
- TeamInfoPBHComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- TeamInfoPBHComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- TeamInfoPBHComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:36Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 56 relationships.
