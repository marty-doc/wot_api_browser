# LSVehicleBoosterFactorsComponent runtime API

- Module: LSVehicleBoosterFactorsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:24Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### LSVehicleBoosterFactorsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LSVehicleBoosterFactorsComponent", 
    "absolute_import", 
    "applyBoosterFactors", 
    "dependency", 
    "getFactorsDiff"
  ]
}

### LSVehicleBoosterFactorsComponent.BATTLE_CTRL_ID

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

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent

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

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent", 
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

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent", 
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

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent", 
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

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent", 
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

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider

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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider", 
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

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onAvatarReady", 
    "applyFactors", 
    "guiSessionProvider", 
    "lsBattleGuiCtrl", 
    "set_factors"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSVehicleBoosterFactorsComponent.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.applyFactors

- Kind: method
- Signature: (self, value, factorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "factorName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSVehicleBoosterFactorsComponent.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent"
}

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.set_factors

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSVehicleBoosterFactorsComponent.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSVehicleBoosterFactorsComponent.applyBoosterFactors

- Kind: function
- Signature: (value, factorName, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "factorName", 
      "factors"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/common/last_stand_common/ls_utils/boosters.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSVehicleBoosterFactorsComponent.getFactorsDiff

- Kind: function
- Signature: (factors1, factors2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "factors1", 
      "factors2"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/common/last_stand_common/ls_utils/boosters.py", 
    "first_line": 18, 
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

- LSVehicleBoosterFactorsComponent.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.applyFactors (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.set_factors (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.lsBattleGuiCtrl (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:24Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 53 relationships.
