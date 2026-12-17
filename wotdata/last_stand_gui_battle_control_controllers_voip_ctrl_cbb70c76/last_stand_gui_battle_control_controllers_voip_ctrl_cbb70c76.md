# last_stand.gui.battle_control.controllers.voip_ctrl runtime API

- Module: last_stand.gui.battle_control.controllers.voip_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:17Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.controllers.voip_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "ARENA_BONUS_TYPE_IDS", 
    "ARENA_PERIOD", 
    "AccountSettingsKeys", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "ClientActionMessage", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "ILSVOIPController", 
    "IS_CHINA", 
    "Keys", 
    "LSVOIPController", 
    "R", 
    "REQUEST_COOLDOWN", 
    "VOIP", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "event_dispatcher", 
    "g_messengerEvents", 
    "getKey", 
    "logging", 
    "ls_account_settings", 
    "typing"
  ]
}

### last_stand.gui.battle_control.controllers.voip_ctrl.ACTION_MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.battle_control.controllers.voip_ctrl.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### last_stand.gui.battle_control.controllers.voip_ctrl.AccountSettingsKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.battle_control.controllers.voip_ctrl.BATTLE_CTRL_ID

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

### last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

### last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage.setMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider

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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider", 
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

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isJoined", 
    "isTeamChannelAvailable", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isTeamChannelAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isTeamVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isVoipSupported

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.toggleChannelConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/interfaces.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_LSVOIPController__clearCooldown", 
    "_LSVOIPController__cooldownCallback", 
    "_LSVOIPController__isPlayerInSquad", 
    "_LSVOIPController__isSoloPlayer", 
    "_LSVOIPController__isTeamChannelAvailable", 
    "_LSVOIPController__messageShown", 
    "_LSVOIPController__onChannelAvailable", 
    "_LSVOIPController__processInfoMessages", 
    "_LSVOIPController__restoreChannelState", 
    "_LSVOIPController__sessionProvider", 
    "_LSVOIPController__subscribe", 
    "_LSVOIPController__tryActivateVOIP", 
    "_LSVOIPController__tryShowInfoMessages", 
    "_LSVOIPController__unsubscribe", 
    "arenaLoadCompleted", 
    "getControllerID", 
    "isJoined", 
    "isTeamChannelAvailable", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "startControl", 
    "stopControl", 
    "toggleChannelConnection", 
    "toggleMute", 
    "voipManager"
  ], 
  "bases": [
    "last_stand.gui.battle_control.interfaces.ILSVOIPController"
  ]
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__clearCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__isPlayerInSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__isSoloPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__onChannelAvailable

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__processInfoMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__restoreChannelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__tryActivateVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__tryShowInfoMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isTeamChannelAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isTeamVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isVoipSupported

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.toggleChannelConnection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "automatic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.toggleMute

- Kind: method
- Signature: (self, isMuted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMuted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/voip_ctrl.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.voipManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController"
}

### last_stand.gui.battle_control.controllers.voip_ctrl.REQUEST_COOLDOWN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

### last_stand.gui.battle_control.controllers.voip_ctrl._logger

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

### last_stand.gui.battle_control.controllers.voip_ctrl.getKey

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.battle_control.controllers.voip_ctrl.ACTION_MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl.AccountSettingsKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage.getMessage (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage.getType (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage.setMessage (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.ClientActionMessage — INHERITS → messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.toggleChannelConnection (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isJoined (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isTeamChannelAvailable (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isTeamVoipEnabled (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isVoipEnabled (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController.isVoipSupported (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.ILSVOIPController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__clearCooldown (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__isPlayerInSquad (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__isSoloPlayer (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__onChannelAvailable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__processInfoMessages (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__restoreChannelState (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__subscribe (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__tryActivateVOIP (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__tryShowInfoMessages (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController._LSVOIPController__unsubscribe (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.arenaLoadCompleted (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.getControllerID (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.startControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.toggleChannelConnection (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.toggleMute (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isJoined (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isTeamChannelAvailable (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isTeamVoipEnabled (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isVoipEnabled (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.isVoipSupported (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController.voipManager (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.voip_ctrl.LSVOIPController — INHERITS → last_stand.gui.battle_control.interfaces.ILSVOIPController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.voip_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- last_stand.gui.battle_control.controllers.voip_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl — IMPORTS → CommandMapping (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl — IMPORTS → Keys (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl — IMPORTS → VOIP (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl — IMPORTS → last_stand.gui.ls_account_settings (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl — IMPORTS → logging (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.voip_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:17Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 85 relationships.
