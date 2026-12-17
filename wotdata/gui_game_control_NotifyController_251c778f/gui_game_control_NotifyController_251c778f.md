# gui.game_control.NotifyController runtime API

- Module: gui.game_control.NotifyController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:40Z
- Symbols: 98
- Resources: 0

## Runtime symbols

### gui.game_control.NotifyController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "IBattleSessionProvider", 
    "INotifyController", 
    "ISettingsCore", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "NotifyController", 
    "POP_UP_CRITERIA", 
    "R", 
    "Settings", 
    "WindowLayer", 
    "_Settings", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "ap_decorators", 
    "backport", 
    "base64compat", 
    "dependency", 
    "event_dispatcher", 
    "events", 
    "g_eventBus", 
    "graphics", 
    "makeHtmlString", 
    "namedtuple", 
    "pickle"
  ]
}

### gui.game_control.NotifyController.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.NotifyController.IBattleSessionProvider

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

### gui.game_control.NotifyController.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

### gui.game_control.NotifyController.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

### gui.game_control.NotifyController.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

### gui.game_control.NotifyController.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

### gui.game_control.NotifyController.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

### gui.game_control.NotifyController.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider"
}

### gui.game_control.NotifyController.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.IBattleSessionProvider", 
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

### gui.game_control.NotifyController.INotifyController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.NotifyController.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.NotifyController.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

### gui.game_control.NotifyController.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

### gui.game_control.NotifyController.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

### gui.game_control.NotifyController.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

### gui.game_control.NotifyController.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.ISettingsCore"
}

### gui.game_control.NotifyController.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.NotifyController.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.NotifyController.NotifyController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "CURRENT_LOW_FPS_WARNING_VERSION", 
    "LOW_FPS_VALUE", 
    "MIN_BATTLE_LENGHT", 
    "_NotifyController__clearCurrentFpsInfo", 
    "_NotifyController__closeSettingsWindow", 
    "_NotifyController__downgradePresetIndex", 
    "_NotifyController__getGraphicsPresetSetting", 
    "_NotifyController__getSettingsWindow", 
    "_NotifyController__handlePlayingTimeOnArena", 
    "_NotifyController__handleUiUpdated", 
    "_NotifyController__isNeedToShowPresetChangingDialog", 
    "_NotifyController__readSettings", 
    "_NotifyController__showI18nDialog", 
    "_NotifyController__updateLowFpsDialogVersion", 
    "_NotifyController__updatePresetSetting", 
    "_NotifyController__wrapHtmlMessage", 
    "_NotifyController__writeSettings", 
    "_startPlayingTimeListening", 
    "_startUIListening", 
    "_stopPlayingTimeListening", 
    "_stopUIListening", 
    "app", 
    "fini", 
    "init", 
    "sessionProvider", 
    "settingsCore", 
    "updateBattleFpsInfo"
  ], 
  "bases": [
    "skeletons.gui.game_control.INotifyController"
  ]
}

### gui.game_control.NotifyController.NotifyController._NotifyController__clearCurrentFpsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._NotifyController__closeSettingsWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._NotifyController__downgradePresetIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._NotifyController__getGraphicsPresetSetting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._NotifyController__getSettingsWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._NotifyController__handlePlayingTimeOnArena

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._NotifyController__handleUiUpdated

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.NotifyController.NotifyController._NotifyController__isNeedToShowPresetChangingDialog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._NotifyController__readSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._NotifyController__showI18nDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.NotifyController.NotifyController._NotifyController__updateLowFpsDialogVersion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._NotifyController__updatePresetSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._NotifyController__wrapHtmlMessage

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._NotifyController__writeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._startPlayingTimeListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._startUIListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._stopPlayingTimeListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController._stopUIListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController.NotifyController"
}

### gui.game_control.NotifyController.NotifyController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.NotifyController.updateBattleFpsInfo

- Kind: method
- Signature: (self, avgBattleFps, battlePlayingTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController.NotifyController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "avgBattleFps", 
      "battlePlayingTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/NotifyController.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.NotifyController.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.NotifyController._Settings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Settings(presetChangingVersion, lastBattleAvgFps)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "lastBattleAvgFps", 
    "presetChangingVersion"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.NotifyController._Settings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController._Settings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController._Settings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Settings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController._Settings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController._Settings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Settings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.NotifyController._Settings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.NotifyController._Settings.lastBattleAvgFps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController._Settings"
}

### gui.game_control.NotifyController._Settings.presetChangingVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.NotifyController._Settings"
}

### gui.game_control.NotifyController.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.NotifyController.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.NotifyController.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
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

- gui.game_control.NotifyController.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.start (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_METHOD → gui.game_control.NotifyController.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.NotifyController.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.NotifyController.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.NotifyController.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.NotifyController.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.NotifyController.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.game_control.NotifyController.IBattleSessionProvider — DECLARES_PROPERTY → gui.game_control.NotifyController.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.game_control.NotifyController.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.NotifyController.INotifyController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_METHOD → gui.game_control.NotifyController.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_PROPERTY → gui.game_control.NotifyController.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_PROPERTY → gui.game_control.NotifyController.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_PROPERTY → gui.game_control.NotifyController.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_PROPERTY → gui.game_control.NotifyController.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.NotifyController.ISettingsCore — DECLARES_PROPERTY → gui.game_control.NotifyController.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.NotifyController.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__clearCurrentFpsInfo (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__closeSettingsWindow (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__downgradePresetIndex (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__getGraphicsPresetSetting (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__getSettingsWindow (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__handlePlayingTimeOnArena (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__handleUiUpdated (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__isNeedToShowPresetChangingDialog (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__readSettings (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__showI18nDialog (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__updateLowFpsDialogVersion (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__updatePresetSetting (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__wrapHtmlMessage (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._NotifyController__writeSettings (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._startPlayingTimeListening (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._startUIListening (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._stopPlayingTimeListening (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController._stopUIListening (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController.fini (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController.init (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_METHOD → gui.game_control.NotifyController.NotifyController.updateBattleFpsInfo (Runtime class dictionary)
- gui.game_control.NotifyController.NotifyController — DECLARES_PROPERTY → gui.game_control.NotifyController.NotifyController.app (Runtime property descriptor)
- gui.game_control.NotifyController.NotifyController — INHERITS → skeletons.gui.game_control.INotifyController (Runtime class __bases__)
- gui.game_control.NotifyController.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.NotifyController.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.NotifyController._Settings — DECLARES_METHOD → gui.game_control.NotifyController._Settings._asdict (Runtime class dictionary)
- gui.game_control.NotifyController._Settings — DECLARES_METHOD → gui.game_control.NotifyController._Settings._make (Runtime class dictionary)
- gui.game_control.NotifyController._Settings — DECLARES_METHOD → gui.game_control.NotifyController._Settings._replace (Runtime class dictionary)
- gui.game_control.NotifyController._Settings — DECLARES_PROPERTY → gui.game_control.NotifyController._Settings.lastBattleAvgFps (Runtime property descriptor)
- gui.game_control.NotifyController._Settings — DECLARES_PROPERTY → gui.game_control.NotifyController._Settings.presetChangingVersion (Runtime property descriptor)
- gui.game_control.NotifyController._Settings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.NotifyController — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.NotifyController — IMPORTS → Settings (Runtime module namespace reference)
- gui.game_control.NotifyController — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- gui.game_control.NotifyController — IMPORTS → gui.app_loader.decorators (Runtime module namespace reference)
- gui.game_control.NotifyController — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.game_control.NotifyController — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.game_control.NotifyController — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.NotifyController — IMPORTS → gui.shared.utils.graphics (Runtime module namespace reference)
- gui.game_control.NotifyController — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.NotifyController — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:40Z | runtime_introspection | Read-only REPL inventory: 98 symbols and 101 relationships.
