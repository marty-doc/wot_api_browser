# FLAvatarComponent runtime API

- Module: FLAvatarComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:45Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### FLAvatarComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleReplay", 
    "CallbackDataNames", 
    "DynamicScriptComponent", 
    "FLAvatarComponent", 
    "FLReplayController", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "dependency", 
    "randomReservesEvents"
  ]
}

### FLAvatarComponent.CallbackDataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "FL_MODIFIER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### FLAvatarComponent.DynamicScriptComponent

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

### FLAvatarComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.DynamicScriptComponent", 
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

### FLAvatarComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

### FLAvatarComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

### FLAvatarComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.DynamicScriptComponent", 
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

### FLAvatarComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

### FLAvatarComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.DynamicScriptComponent", 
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

### FLAvatarComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.DynamicScriptComponent", 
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

### FLAvatarComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.DynamicScriptComponent"
}

### FLAvatarComponent.FLAvatarComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_FLAvatarComponent__guiSessionProvider", 
    "_onAvatarReady", 
    "callCtrl", 
    "onDestroy", 
    "onTeamLivesRestored", 
    "updatePlayerLives", 
    "updateRespawnCooldowns", 
    "updateRespawnInfo", 
    "updateRespawnVehicles", 
    "updateVehicleLimits"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### FLAvatarComponent.FLAvatarComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/FLAvatarComponent.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FLAvatarComponent.FLAvatarComponent.callCtrl

- Kind: method
- Signature: (self, func, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "frontline/scripts/client/FLAvatarComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### FLAvatarComponent.FLAvatarComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/FLAvatarComponent.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FLAvatarComponent.FLAvatarComponent.onTeamLivesRestored

- Kind: method
- Signature: (self, teams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/FLAvatarComponent.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FLAvatarComponent.FLAvatarComponent.updatePlayerLives

- Kind: method
- Signature: (self, lives)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lives"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/FLAvatarComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FLAvatarComponent.FLAvatarComponent.updateRespawnCooldowns

- Kind: method
- Signature: (self, cooldowns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cooldowns"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/FLAvatarComponent.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FLAvatarComponent.FLAvatarComponent.updateRespawnInfo

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/FLAvatarComponent.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FLAvatarComponent.FLAvatarComponent.updateRespawnVehicles

- Kind: method
- Signature: (self, vehsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/FLAvatarComponent.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FLAvatarComponent.FLAvatarComponent.updateVehicleLimits

- Kind: method
- Signature: (self, respawnLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLAvatarComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnLimits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/FLAvatarComponent.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FLAvatarComponent.FLReplayController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "delDataCallback", 
    "serializeCallbackData", 
    "setDataCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### FLAvatarComponent.FLReplayController.delDataCallback

- Kind: method
- Signature: (eventName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLReplayController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "eventName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/FLReplayController.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FLAvatarComponent.FLReplayController.serializeCallbackData

- Kind: method
- Signature: (eventName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLReplayController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "eventName", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/FLReplayController.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FLAvatarComponent.FLReplayController.setDataCallback

- Kind: method
- Signature: (eventName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.FLReplayController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "eventName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/FLReplayController.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FLAvatarComponent.IBattleSessionProvider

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

### FLAvatarComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FLAvatarComponent.IBattleSessionProvider"
}

### FLAvatarComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FLAvatarComponent.IBattleSessionProvider", 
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

### FLAvatarComponent.randomReservesEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onUpdate", 
      "type": "Event.Event"
    }, 
    {
      "name": "onSelectedReserve", 
      "type": "Event.Event"
    }, 
    {
      "name": "onChangedReservesModifier", 
      "type": "Event.Event"
    }, 
    {
      "name": "hidePanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShownPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShowPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "showPanel", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReservesEvents.ReservesEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- FLAvatarComponent.CallbackDataNames — INHERITS → __builtin__.object (Runtime class __bases__)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_METHOD → FLAvatarComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_METHOD → FLAvatarComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_METHOD → FLAvatarComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_METHOD → FLAvatarComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_PROPERTY → FLAvatarComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_PROPERTY → FLAvatarComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_PROPERTY → FLAvatarComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- FLAvatarComponent.DynamicScriptComponent — DECLARES_PROPERTY → FLAvatarComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- FLAvatarComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent._onAvatarReady (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.callCtrl (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.onDestroy (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.onTeamLivesRestored (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.updatePlayerLives (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.updateRespawnCooldowns (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.updateRespawnInfo (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.updateRespawnVehicles (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — DECLARES_METHOD → FLAvatarComponent.FLAvatarComponent.updateVehicleLimits (Runtime class dictionary)
- FLAvatarComponent.FLAvatarComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- FLAvatarComponent.FLReplayController — DECLARES_METHOD → FLAvatarComponent.FLReplayController.delDataCallback (Runtime class dictionary)
- FLAvatarComponent.FLReplayController — DECLARES_METHOD → FLAvatarComponent.FLReplayController.serializeCallbackData (Runtime class dictionary)
- FLAvatarComponent.FLReplayController — DECLARES_METHOD → FLAvatarComponent.FLReplayController.setDataCallback (Runtime class dictionary)
- FLAvatarComponent.FLReplayController — INHERITS → __builtin__.object (Runtime class __bases__)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.start (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_METHOD → FLAvatarComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_PROPERTY → FLAvatarComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_PROPERTY → FLAvatarComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_PROPERTY → FLAvatarComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_PROPERTY → FLAvatarComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_PROPERTY → FLAvatarComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider — DECLARES_PROPERTY → FLAvatarComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- FLAvatarComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- FLAvatarComponent — EXPOSES_RUNTIME_INSTANCE → ReservesEvents.ReservesEvents (Instance found in module global namespace)
- FLAvatarComponent — IMPORTS → BattleReplay (Runtime module namespace reference)
- FLAvatarComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:45Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 63 relationships.
