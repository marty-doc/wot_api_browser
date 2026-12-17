# gui.Scaleform.managers.battle_input runtime API

- Module: gui.Scaleform.managers.battle_input
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:29Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### gui.Scaleform.managers.battle_input

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleGUIKeyHandler", 
    "BattleGameInputMgr", 
    "CTRL_MODE_NAME", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "ICommendationsController", 
    "Keys", 
    "SoftException", 
    "absolute_import", 
    "aih_global_binding", 
    "avatar_getter", 
    "dependency", 
    "event_dispatcher", 
    "isPlayerAvatar"
  ]
}

### gui.Scaleform.managers.battle_input.BattleGUIKeyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handleEscKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.battle_input.BattleGUIKeyHandler.handleEscKey

- Kind: method
- Signature: (self, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGUIKeyHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/battle_input.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleGameInputMgr__consumers", 
    "_BattleGameInputMgr__ctrlModeName", 
    "_BattleGameInputMgr__keyHandlers", 
    "commendationsCtrl", 
    "enterGuiControlMode", 
    "guiSessionProvider", 
    "handleKey", 
    "hasGuiControlModeConsumers", 
    "leaveGuiControlMode", 
    "registerGuiKeyHandler", 
    "start", 
    "stop", 
    "unregisterGuiKeyHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.enterGuiControlMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "consumerID", 
      "cursorVisible", 
      "enableAiming", 
      "stopVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/managers/battle_input.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr", 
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
    "filename": "scripts/client/gui/Scaleform/managers/battle_input.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.hasGuiControlModeConsumers

- Kind: method
- Signature: (self, *consumersIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/battle_input.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.leaveGuiControlMode

- Kind: method
- Signature: (self, consumerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/battle_input.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.registerGuiKeyHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/battle_input.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/battle_input.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/battle_input.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.battle_input.BattleGameInputMgr.unregisterGuiKeyHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.BattleGameInputMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/managers/battle_input.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.managers.battle_input.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider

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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider"
}

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.managers.battle_input.IBattleSessionProvider", 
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

### gui.Scaleform.managers.battle_input.ICommendationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isCommendationsEnabled", 
    "isLiveTagsEnabled", 
    "onSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.managers.battle_input.ICommendationsController.isCommendationsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.ICommendationsController"
}

### gui.Scaleform.managers.battle_input.ICommendationsController.isLiveTagsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.battle_input.ICommendationsController"
}

### gui.Scaleform.managers.battle_input.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.managers.battle_input.isPlayerAvatar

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

- gui.Scaleform.managers.battle_input.BattleGUIKeyHandler — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGUIKeyHandler.handleEscKey (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGUIKeyHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.enterGuiControlMode (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.handleKey (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.hasGuiControlModeConsumers (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.leaveGuiControlMode (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.registerGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.start (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.stop (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — DECLARES_METHOD → gui.Scaleform.managers.battle_input.BattleGameInputMgr.unregisterGuiKeyHandler (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.BattleGameInputMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.managers.battle_input.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.ICommendationsController — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.ICommendationsController — DECLARES_PROPERTY → gui.Scaleform.managers.battle_input.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- gui.Scaleform.managers.battle_input.ICommendationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.managers.battle_input.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.managers.battle_input — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input — IMPORTS → Keys (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.managers.battle_input — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:29Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 58 relationships.
