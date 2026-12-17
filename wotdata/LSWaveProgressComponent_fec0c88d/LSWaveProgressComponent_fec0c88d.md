# LSWaveProgressComponent runtime API

- Module: LSWaveProgressComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:39Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### LSWaveProgressComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LSWaveProgressComponent", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### LSWaveProgressComponent.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### LSWaveProgressComponent.DynamicScriptComponent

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

### LSWaveProgressComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent", 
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

### LSWaveProgressComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent"
}

### LSWaveProgressComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent"
}

### LSWaveProgressComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent", 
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

### LSWaveProgressComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent"
}

### LSWaveProgressComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent", 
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

### LSWaveProgressComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent", 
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

### LSWaveProgressComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.DynamicScriptComponent"
}

### LSWaveProgressComponent.IBattleSessionProvider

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

### LSWaveProgressComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

### LSWaveProgressComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

### LSWaveProgressComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

### LSWaveProgressComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

### LSWaveProgressComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

### LSWaveProgressComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider"
}

### LSWaveProgressComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.IBattleSessionProvider", 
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

### LSWaveProgressComponent.LSWaveProgressComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_onAvatarReady", 
    "guiSessionProvider", 
    "lsBattleGuiCtrl", 
    "set_convoyDistanceIndicator", 
    "set_convoyHealth", 
    "set_convoyStatus", 
    "set_enemiesInfo", 
    "set_enemiesStatus", 
    "set_healthBreakpoints"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSWaveProgressComponent.LSWaveProgressComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSWaveProgressComponent.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSWaveProgressComponent.LSWaveProgressComponent.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent"
}

### LSWaveProgressComponent.LSWaveProgressComponent.set_convoyDistanceIndicator

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSWaveProgressComponent.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSWaveProgressComponent.LSWaveProgressComponent.set_convoyHealth

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSWaveProgressComponent.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSWaveProgressComponent.LSWaveProgressComponent.set_convoyStatus

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSWaveProgressComponent.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSWaveProgressComponent.LSWaveProgressComponent.set_enemiesInfo

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSWaveProgressComponent.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSWaveProgressComponent.LSWaveProgressComponent.set_enemiesStatus

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSWaveProgressComponent.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSWaveProgressComponent.LSWaveProgressComponent.set_healthBreakpoints

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSWaveProgressComponent.LSWaveProgressComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSWaveProgressComponent.py", 
    "first_line": 33, 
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

- LSWaveProgressComponent.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- LSWaveProgressComponent.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSWaveProgressComponent.DynamicScriptComponent — DECLARES_METHOD → LSWaveProgressComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSWaveProgressComponent.DynamicScriptComponent — DECLARES_METHOD → LSWaveProgressComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSWaveProgressComponent.DynamicScriptComponent — DECLARES_METHOD → LSWaveProgressComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSWaveProgressComponent.DynamicScriptComponent — DECLARES_METHOD → LSWaveProgressComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSWaveProgressComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSWaveProgressComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSWaveProgressComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSWaveProgressComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSWaveProgressComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSWaveProgressComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSWaveProgressComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSWaveProgressComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSWaveProgressComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_METHOD → LSWaveProgressComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSWaveProgressComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSWaveProgressComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSWaveProgressComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSWaveProgressComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSWaveProgressComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSWaveProgressComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSWaveProgressComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSWaveProgressComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- LSWaveProgressComponent.LSWaveProgressComponent — DECLARES_METHOD → LSWaveProgressComponent.LSWaveProgressComponent._onAvatarReady (Runtime class dictionary)
- LSWaveProgressComponent.LSWaveProgressComponent — DECLARES_METHOD → LSWaveProgressComponent.LSWaveProgressComponent.set_convoyDistanceIndicator (Runtime class dictionary)
- LSWaveProgressComponent.LSWaveProgressComponent — DECLARES_METHOD → LSWaveProgressComponent.LSWaveProgressComponent.set_convoyHealth (Runtime class dictionary)
- LSWaveProgressComponent.LSWaveProgressComponent — DECLARES_METHOD → LSWaveProgressComponent.LSWaveProgressComponent.set_convoyStatus (Runtime class dictionary)
- LSWaveProgressComponent.LSWaveProgressComponent — DECLARES_METHOD → LSWaveProgressComponent.LSWaveProgressComponent.set_enemiesInfo (Runtime class dictionary)
- LSWaveProgressComponent.LSWaveProgressComponent — DECLARES_METHOD → LSWaveProgressComponent.LSWaveProgressComponent.set_enemiesStatus (Runtime class dictionary)
- LSWaveProgressComponent.LSWaveProgressComponent — DECLARES_METHOD → LSWaveProgressComponent.LSWaveProgressComponent.set_healthBreakpoints (Runtime class dictionary)
- LSWaveProgressComponent.LSWaveProgressComponent — DECLARES_PROPERTY → LSWaveProgressComponent.LSWaveProgressComponent.lsBattleGuiCtrl (Runtime property descriptor)
- LSWaveProgressComponent.LSWaveProgressComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSWaveProgressComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- LSWaveProgressComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:39Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 58 relationships.
