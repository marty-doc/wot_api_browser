# last_stand.gui.scaleform.daapi.view.battle.voip_helper runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.voip_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:10Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.voip_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "InputHandler", 
    "Keys", 
    "LSVoipHelper", 
    "R", 
    "SOUND", 
    "SoundGroups", 
    "VOIP", 
    "_KEY_NONE_TEXT", 
    "_VOICE_CHAT_ENTER_SOUND_EVENT", 
    "_VOICE_CHAT_EXIT_SOUND_EVENT", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_keyEventHandlers", 
    "getKey", 
    "getReadableKey", 
    "typing", 
    "weakref"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.BATTLE_CTRL_ID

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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider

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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore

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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore", 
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

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_LSVoipHelper__component", 
    "_LSVoipHelper__getKeyBind", 
    "_LSVoipHelper__handleKeyDown", 
    "_LSVoipHelper__handleKeyUp", 
    "_LSVoipHelper__handleVoipStatusKeyEvent", 
    "_LSVoipHelper__isAvailable", 
    "_LSVoipHelper__sessionProvider", 
    "_LSVoipHelper__settingsCore", 
    "_LSVoipHelper__subscribe", 
    "_LSVoipHelper__unsubscribe", 
    "_LSVoipHelper__update", 
    "_onSettingsChanged", 
    "_playsound", 
    "_updateMapping", 
    "_voipController", 
    "dispose", 
    "isEnabled", 
    "isJoined", 
    "populate", 
    "toggleChannelConnection", 
    "toggleMute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__getKeyBind

- Kind: method
- Signature: (cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__handleKeyDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__handleKeyUp

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__handleVoipStatusKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__update

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._playsound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._updateMapping

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._voipController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.toggleChannelConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.toggleMute

- Kind: method
- Signature: (self, isMuted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMuted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/voip_helper.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper._VOICE_CHAT_ENTER_SOUND_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper._VOICE_CHAT_EXIT_SOUND_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.getKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.voip_helper.getReadableKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 217, 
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

- last_stand.gui.scaleform.daapi.view.battle.voip_helper.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.applySetting (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.applySettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.applyStorages (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.clear (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.clearStorages (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.confirmChanges (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.getApplyMethod (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.getSetting (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.init (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.isSettingChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.packSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.previewSetting (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.revertSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.interfaceScale (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.isReady (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.options (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.serverSettings (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore.storages (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__getKeyBind (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__handleKeyDown (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__handleKeyUp (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__handleVoipStatusKeyEvent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__subscribe (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__unsubscribe (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._LSVoipHelper__update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._onSettingsChanged (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._playsound (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._updateMapping (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.toggleChannelConnection (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.toggleMute (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper._voipController (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.isEnabled (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper.isJoined (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.LSVoipHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper.SOUND — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper — IMPORTS → CommandMapping (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper — IMPORTS → Keys (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper — IMPORTS → SoundGroups (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper — IMPORTS → VOIP (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper — IMPORTS → gui.InputHandler (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper — IMPORTS → typing (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.voip_helper — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:10Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 88 relationships.
