# TargetDesignatorTeamController runtime API

- Module: TargetDesignatorTeamController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:34Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### TargetDesignatorTeamController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LocationMarkerSubType", 
    "TargetDesignatorTeamController", 
    "Vector3", 
    "_UNSPOTTED_MARKER_HIT", 
    "_debug", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

### TargetDesignatorTeamController.DynamicScriptComponent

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

### TargetDesignatorTeamController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent", 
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

### TargetDesignatorTeamController.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent"
}

### TargetDesignatorTeamController.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent"
}

### TargetDesignatorTeamController.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent", 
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

### TargetDesignatorTeamController.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent"
}

### TargetDesignatorTeamController.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent", 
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

### TargetDesignatorTeamController.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent", 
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

### TargetDesignatorTeamController.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.DynamicScriptComponent"
}

### TargetDesignatorTeamController.IBattleSessionProvider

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

### TargetDesignatorTeamController.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider"
}

### TargetDesignatorTeamController.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.IBattleSessionProvider", 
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

### TargetDesignatorTeamController.LocationMarkerSubType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ATTENTION_TO_MARKER_SUBTYPE", 
    "FLAG_POINT_SUBTYPE", 
    "GOING_TO_MARKER_SUBTYPE", 
    "NAVIGATION_POINT_SUBTYPE", 
    "PREBATTLE_WAYPOINT_SUBTYPE", 
    "SHOOTING_POINT_SUBTYPE", 
    "SPG_AIM_AREA_SUBTYPE", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER_HIT", 
    "VEHICLE_SPOTPOINT_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### TargetDesignatorTeamController.TargetDesignatorTeamController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TargetDesignatorTeamController__updateMarkers", 
    "onDestroy", 
    "session", 
    "set_unspottedMarkers"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### TargetDesignatorTeamController.TargetDesignatorTeamController._TargetDesignatorTeamController__updateMarkers

- Kind: method
- Signature: (self, oldMarkers, newMarkers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.TargetDesignatorTeamController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldMarkers", 
      "newMarkers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TargetDesignatorTeamController.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TargetDesignatorTeamController.TargetDesignatorTeamController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.TargetDesignatorTeamController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TargetDesignatorTeamController.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TargetDesignatorTeamController.TargetDesignatorTeamController.set_unspottedMarkers

- Kind: method
- Signature: (self, oldMarkers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.TargetDesignatorTeamController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldMarkers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TargetDesignatorTeamController.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TargetDesignatorTeamController.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### TargetDesignatorTeamController.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "TargetDesignatorTeamController.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### TargetDesignatorTeamController.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "TargetDesignatorTeamController.Vector3"
}

### TargetDesignatorTeamController._UNSPOTTED_MARKER_HIT

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "__objclass__", 
      "type": "enum.EnumMeta"
    }, 
    {
      "name": "_value_", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_name_", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "chat_commands_consts.LocationMarkerSubType"
}

### TargetDesignatorTeamController._debug

- Kind: function
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1152, 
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

- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_METHOD → TargetDesignatorTeamController.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_METHOD → TargetDesignatorTeamController.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_METHOD → TargetDesignatorTeamController.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_METHOD → TargetDesignatorTeamController.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_PROPERTY → TargetDesignatorTeamController.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_PROPERTY → TargetDesignatorTeamController.DynamicScriptComponent._isValid (Runtime property descriptor)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_PROPERTY → TargetDesignatorTeamController.DynamicScriptComponent.keyName (Runtime property descriptor)
- TargetDesignatorTeamController.DynamicScriptComponent — DECLARES_PROPERTY → TargetDesignatorTeamController.DynamicScriptComponent.spaceID (Runtime property descriptor)
- TargetDesignatorTeamController.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.exit (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.getCtx (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.start (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.stop (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_METHOD → TargetDesignatorTeamController.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTeamController.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTeamController.IBattleSessionProvider.battleCache (Runtime property descriptor)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTeamController.IBattleSessionProvider.dynamic (Runtime property descriptor)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTeamController.IBattleSessionProvider.invitations (Runtime property descriptor)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTeamController.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- TargetDesignatorTeamController.IBattleSessionProvider — DECLARES_PROPERTY → TargetDesignatorTeamController.IBattleSessionProvider.shared (Runtime property descriptor)
- TargetDesignatorTeamController.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- TargetDesignatorTeamController.LocationMarkerSubType — INHERITS → enum.Enum (Runtime class __bases__)
- TargetDesignatorTeamController.TargetDesignatorTeamController — DECLARES_METHOD → TargetDesignatorTeamController.TargetDesignatorTeamController._TargetDesignatorTeamController__updateMarkers (Runtime class dictionary)
- TargetDesignatorTeamController.TargetDesignatorTeamController — DECLARES_METHOD → TargetDesignatorTeamController.TargetDesignatorTeamController.onDestroy (Runtime class dictionary)
- TargetDesignatorTeamController.TargetDesignatorTeamController — DECLARES_METHOD → TargetDesignatorTeamController.TargetDesignatorTeamController.set_unspottedMarkers (Runtime class dictionary)
- TargetDesignatorTeamController.TargetDesignatorTeamController — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.angle (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.cross2D (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.distSqrTo (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.distTo (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.dot (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.flatDistSqrTo (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.flatDistTo (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.getVector (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.isFinite (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.isZero (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.list (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.normalise (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.scale (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.set (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.setPitchYaw (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.setVector (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.signedAngle (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_METHOD → TargetDesignatorTeamController.Vector3.tuple (Runtime class dictionary)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.isReference (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.length (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.lengthSquared (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.pitch (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.x (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.y (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.yaw (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — DECLARES_PROPERTY → TargetDesignatorTeamController.Vector3.z (Runtime property descriptor)
- TargetDesignatorTeamController.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- TargetDesignatorTeamController — EXPOSES_RUNTIME_INSTANCE → chat_commands_consts.LocationMarkerSubType (Instance found in module global namespace)
- TargetDesignatorTeamController — IMPORTS → helpers.dependency (Runtime module namespace reference)
- TargetDesignatorTeamController — IMPORTS → logging (Runtime module namespace reference)
- TargetDesignatorTeamController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:34Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 81 relationships.
