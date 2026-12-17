# gui.Scaleform.daapi.view.battle.shared.status_notifications.panel runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.status_notifications.panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:31Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "CROSSHAIR_VIEW_ID", 
    "IBattleSessionProvider", 
    "MethodsRules", 
    "StatusNotificationTimerPanel", 
    "StatusNotificationsPanelMeta", 
    "_COLORS", 
    "_logger", 
    "absolute_import", 
    "components", 
    "dependency", 
    "g_replayEvents", 
    "gui_event_dispatcher", 
    "isAutoReloadGun", 
    "logging", 
    "replay_components"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.CROSSHAIR_VIEW_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCADE", 
    "POSTMORTEM", 
    "SNIPER", 
    "STRATEGIC", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.delay

- Kind: method
- Signature: (self, delayerName, notification, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delayerName", 
      "notification"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.isDelayerProcessed

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.isSkipable

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.processDelayer

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.skip

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.skipListenerNotification

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_DEFAULT_Y_SHIFT", 
    "_StatusNotificationTimerPanel__logDataCollection", 
    "_StatusNotificationTimerPanel__onCollectionUpdated", 
    "_StatusNotificationTimerPanel__onCrosshairViewChanged", 
    "_StatusNotificationTimerPanel__onReplayPaused", 
    "_StatusNotificationTimerPanel__onTimeWarpFinish", 
    "_StatusNotificationTimerPanel__setVerticalOffset", 
    "_VERTICAL_SHIFT_WITH_AUTOLOADER_IN_SNIPER_MODE", 
    "_addListeners", 
    "_addNotificationTimerSetting", 
    "_calcVerticalOffset", 
    "_dispose", 
    "_generateItems", 
    "_generateNotificationTimerSettings", 
    "_getComponentClass", 
    "_onVehicleControlling", 
    "_populate", 
    "_removeListeners", 
    "_sessionProvider", 
    "_updatePanelPosition"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StatusNotificationsPanelMeta.StatusNotificationsPanelMeta", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__logDataCollection

- Kind: method
- Signature: (cls, vOs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vOs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCollectionUpdated

- Kind: method
- Signature: (self, vOs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vOs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCrosshairViewChanged

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onReplayPaused

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPaused"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onTimeWarpFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__setVerticalOffset

- Kind: method
- Signature: (self, verticalOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "verticalOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._addNotificationTimerSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 15, 
    "argument_names": [
      "self", 
      "data", 
      "typeId", 
      "iconName", 
      "linkage", 
      "color", 
      "noiseVisible", 
      "text", 
      "countdownVisible", 
      "iconOffsetY", 
      "iconSmallName", 
      "isReversedTimerDirection", 
      "canBlink", 
      "descriptionFontSize", 
      "descriptionOffsetY"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "orange", 
      "False", 
      "", 
      "True", 
      "0", 
      "", 
      "False", 
      "False", 
      "14", 
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._calcVerticalOffset

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._generateItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._generateNotificationTimerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._getComponentClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._onVehicleControlling

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._updatePanelPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/status_notifications/panel.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setDataS", 
    "as_setInitDataS", 
    "as_setSpeedS", 
    "as_setVerticalOffsetS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setDataS

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StatusNotificationsPanelMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StatusNotificationsPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setSpeedS

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StatusNotificationsPanelMeta.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setVerticalOffsetS

- Kind: method
- Signature: (self, offsetY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offsetY"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StatusNotificationsPanelMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel._COLORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CUSTOM", 
    "GRAY", 
    "GREEN", 
    "GREEN_DISABLED", 
    "LIGHT_BLUE", 
    "ORANGE", 
    "ORANGE_WARNING", 
    "RED", 
    "WHITE", 
    "YELLOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.g_replayEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

### gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.isAutoReloadGun

- Kind: function
- Signature: (gun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gun"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 60, 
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

- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.CROSSHAIR_VIEW_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.delay (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.isSkipable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.processDelayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.skip (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.MethodsRules — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__logDataCollection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCollectionUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onCrosshairViewChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onReplayPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__onTimeWarpFinish (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._StatusNotificationTimerPanel__setVerticalOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._addNotificationTimerSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._calcVerticalOffset (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._generateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._generateNotificationTimerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._getComponentClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel._updatePanelPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — INHERITS → gui.Scaleform.daapi.view.meta.StatusNotificationsPanelMeta.StatusNotificationsPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationTimerPanel — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setSpeedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta.as_setVerticalOffsetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel.StatusNotificationsPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel._COLORS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → gui.Scaleform.daapi.view.battle.shared.status_notifications.components (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → gui.Scaleform.daapi.view.battle.shared.status_notifications.replay_components (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.status_notifications.panel — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:31Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 79 relationships.
