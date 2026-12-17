# gui.battle_control.arena_info.invitations runtime API

- Module: gui.battle_control.arena_info.invitations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:50Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### gui.battle_control.arena_info.invitations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleReplay", 
    "CallbackDataNames", 
    "EpicRoster", 
    "IBattleSessionProvider", 
    "INVITATION_TYPE", 
    "ISquadInvitationsHandler", 
    "SendInvitesCtx", 
    "SequenceIDGenerator", 
    "SquadInvitationsFilter", 
    "SquadRoster", 
    "_STATUS", 
    "_SquadInvitationsHandler", 
    "_SquadInvitationsPlayer", 
    "_SquadInvitationsRecorder", 
    "absolute_import", 
    "adisp_process", 
    "createInvitationsHandler", 
    "dependency", 
    "prbInvitesProperty", 
    "zip"
  ]
}

### gui.battle_control.arena_info.invitations.CallbackDataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.invitations.EpicRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "MAX_VEHICLES", 
    "MIN_VEHICLES", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### gui.battle_control.arena_info.invitations.IBattleSessionProvider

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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider"
}

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.IBattleSessionProvider", 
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

### gui.battle_control.arena_info.invitations.INVITATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "INVITATION_TYPE_FROM_ARENA_BONUS_TYPE_MAPPING", 
    "LAST_STAND", 
    "MAPBOX", 
    "RANGE", 
    "SQUAD", 
    "TYPES_WITH_EXTRA_DATA", 
    "invitationTypeFromArenaBonusType"
  ], 
  "bases": []
}

### gui.battle_control.arena_info.invitations.INVITATION_TYPE.invitationTypeFromArenaBonusType

- Kind: method
- Signature: (arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.INVITATION_TYPE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.ISquadInvitationsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "accept", 
    "clear", 
    "reject", 
    "send"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.accept

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.ISquadInvitationsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.ISquadInvitationsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.reject

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.ISquadInvitationsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.send

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.ISquadInvitationsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SendInvitesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getComment", 
    "getCooldown", 
    "getPlayerIDs", 
    "getRequestType"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.battle_control.arena_info.invitations.SendInvitesCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SendInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/requests/context.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SendInvitesCtx.getCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SendInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/requests/context.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SendInvitesCtx.getPlayerIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SendInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/requests/context.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SendInvitesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SendInvitesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/requests/context.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.invitations.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.SequenceIDGenerator"
}

### gui.battle_control.arena_info.invitations.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations.SequenceIDGenerator"
}

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SquadInvitationsFilter__arenaUniqueID", 
    "_SquadInvitationsFilter__isInviteValid", 
    "_SquadInvitationsFilter__isReceivingProhibited", 
    "_SquadInvitationsFilter__isSendingProhibited", 
    "_SquadInvitationsFilter__received", 
    "_SquadInvitationsFilter__sent", 
    "addReceivedInvite", 
    "addSentInvite", 
    "filterReceivedInvites", 
    "filterSentInvites", 
    "isReceivingProhibited", 
    "isSendingProhibited", 
    "setArenaUniqueID", 
    "updatePersonalInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter._SquadInvitationsFilter__isInviteValid

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.addReceivedInvite

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.addSentInvite

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.filterReceivedInvites

- Kind: method
- Signature: (self, getter, added, changed, deleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "getter", 
      "added", 
      "changed", 
      "deleted"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.filterSentInvites

- Kind: method
- Signature: (self, getter, added, changed, deleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "getter", 
      "added", 
      "changed", 
      "deleted"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.isReceivingProhibited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.isSendingProhibited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.setArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SquadInvitationsFilter.updatePersonalInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations.SquadInvitationsFilter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.SquadRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### gui.battle_control.arena_info.invitations._STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FORBIDDEN_BY_RECEIVER", 
    "FORBIDDEN_BY_SENDER", 
    "NONE", 
    "RECEIVED_FROM", 
    "RECEIVED_INACTIVE", 
    "SENT_INACTIVE", 
    "SENT_TO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SquadInvitationsHandler__getInviteID", 
    "_SquadInvitationsHandler__onSendInviteToSquad", 
    "_SquadInvitationsHandler__sessionProvider", 
    "accept", 
    "clear", 
    "prbInvites", 
    "reject", 
    "send"
  ], 
  "bases": [
    "skeletons.gui.battle_session.ISquadInvitationsHandler"
  ]
}

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler._SquadInvitationsHandler__getInviteID

- Kind: method
- Signature: (self, sessionID, isCreator, incomingInvites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sessionID", 
      "isCreator", 
      "incomingInvites"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler._SquadInvitationsHandler__onSendInviteToSquad

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler", 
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

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler.accept

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler.prbInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler"
}

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler.reject

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations._SquadInvitationsHandler.send

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations._SquadInvitationsPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SquadInvitationsPlayer__onAccept", 
    "_SquadInvitationsPlayer__onReject", 
    "_SquadInvitationsPlayer__onSend", 
    "clear"
  ], 
  "bases": [
    "gui.battle_control.arena_info.invitations._SquadInvitationsHandler"
  ]
}

### gui.battle_control.arena_info.invitations._SquadInvitationsPlayer._SquadInvitationsPlayer__onAccept

- Kind: method
- Signature: (self, _, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations._SquadInvitationsPlayer._SquadInvitationsPlayer__onReject

- Kind: method
- Signature: (self, _, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations._SquadInvitationsPlayer._SquadInvitationsPlayer__onSend

- Kind: method
- Signature: (self, _, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations._SquadInvitationsPlayer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations._SquadInvitationsRecorder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SquadInvitationsRecorder__idGen", 
    "accept", 
    "reject", 
    "send"
  ], 
  "bases": [
    "gui.battle_control.arena_info.invitations._SquadInvitationsHandler"
  ]
}

### gui.battle_control.arena_info.invitations._SquadInvitationsRecorder.accept

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsRecorder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations._SquadInvitationsRecorder.reject

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsRecorder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations._SquadInvitationsRecorder.send

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.arena_info.invitations._SquadInvitationsRecorder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.adisp_process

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

### gui.battle_control.arena_info.invitations.createInvitationsHandler

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/invitations.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.arena_info.invitations.prbInvitesProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.battle_control.arena_info.invitations.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.arena_info.invitations.CallbackDataNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.EpicRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.arena_info.invitations.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.invitations.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.invitations.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.invitations.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.invitations.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.invitations.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.arena_info.invitations.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.INVITATION_TYPE — DECLARES_METHOD → gui.battle_control.arena_info.invitations.INVITATION_TYPE.invitationTypeFromArenaBonusType (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.ISquadInvitationsHandler — DECLARES_METHOD → gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.accept (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.ISquadInvitationsHandler — DECLARES_METHOD → gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.clear (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.ISquadInvitationsHandler — DECLARES_METHOD → gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.reject (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.ISquadInvitationsHandler — DECLARES_METHOD → gui.battle_control.arena_info.invitations.ISquadInvitationsHandler.send (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.ISquadInvitationsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.SendInvitesCtx — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SendInvitesCtx.getComment (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SendInvitesCtx — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SendInvitesCtx.getCooldown (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SendInvitesCtx — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SendInvitesCtx.getPlayerIDs (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SendInvitesCtx — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SendInvitesCtx.getRequestType (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SendInvitesCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.SequenceIDGenerator — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SequenceIDGenerator — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SequenceIDGenerator.max (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SequenceIDGenerator — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SequenceIDGenerator.next (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SequenceIDGenerator — DECLARES_PROPERTY → gui.battle_control.arena_info.invitations.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.SequenceIDGenerator — DECLARES_PROPERTY → gui.battle_control.arena_info.invitations.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.battle_control.arena_info.invitations.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SquadInvitationsFilter._SquadInvitationsFilter__isInviteValid (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SquadInvitationsFilter.addReceivedInvite (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SquadInvitationsFilter.addSentInvite (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SquadInvitationsFilter.filterReceivedInvites (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SquadInvitationsFilter.filterSentInvites (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SquadInvitationsFilter.isReceivingProhibited (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SquadInvitationsFilter.isSendingProhibited (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SquadInvitationsFilter.setArenaUniqueID (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter — DECLARES_METHOD → gui.battle_control.arena_info.invitations.SquadInvitationsFilter.updatePersonalInfo (Runtime class dictionary)
- gui.battle_control.arena_info.invitations.SquadInvitationsFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.SquadRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- gui.battle_control.arena_info.invitations._STATUS — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler — DECLARES_METHOD → gui.battle_control.arena_info.invitations._SquadInvitationsHandler._SquadInvitationsHandler__getInviteID (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler — DECLARES_METHOD → gui.battle_control.arena_info.invitations._SquadInvitationsHandler._SquadInvitationsHandler__onSendInviteToSquad (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler — DECLARES_METHOD → gui.battle_control.arena_info.invitations._SquadInvitationsHandler.accept (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler — DECLARES_METHOD → gui.battle_control.arena_info.invitations._SquadInvitationsHandler.clear (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler — DECLARES_METHOD → gui.battle_control.arena_info.invitations._SquadInvitationsHandler.reject (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler — DECLARES_METHOD → gui.battle_control.arena_info.invitations._SquadInvitationsHandler.send (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler — DECLARES_PROPERTY → gui.battle_control.arena_info.invitations._SquadInvitationsHandler.prbInvites (Runtime property descriptor)
- gui.battle_control.arena_info.invitations._SquadInvitationsHandler — INHERITS → skeletons.gui.battle_session.ISquadInvitationsHandler (Runtime class __bases__)
- gui.battle_control.arena_info.invitations._SquadInvitationsPlayer — DECLARES_METHOD → gui.battle_control.arena_info.invitations._SquadInvitationsPlayer._SquadInvitationsPlayer__onAccept (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsPlayer — DECLARES_METHOD → gui.battle_control.arena_info.invitations._SquadInvitationsPlayer._SquadInvitationsPlayer__onReject (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsPlayer — DECLARES_METHOD → gui.battle_control.arena_info.invitations._SquadInvitationsPlayer._SquadInvitationsPlayer__onSend (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsPlayer — DECLARES_METHOD → gui.battle_control.arena_info.invitations._SquadInvitationsPlayer.clear (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsPlayer — INHERITS → gui.battle_control.arena_info.invitations._SquadInvitationsHandler (Runtime class __bases__)
- gui.battle_control.arena_info.invitations._SquadInvitationsRecorder — DECLARES_METHOD → gui.battle_control.arena_info.invitations._SquadInvitationsRecorder.accept (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsRecorder — DECLARES_METHOD → gui.battle_control.arena_info.invitations._SquadInvitationsRecorder.reject (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsRecorder — DECLARES_METHOD → gui.battle_control.arena_info.invitations._SquadInvitationsRecorder.send (Runtime class dictionary)
- gui.battle_control.arena_info.invitations._SquadInvitationsRecorder — INHERITS → gui.battle_control.arena_info.invitations._SquadInvitationsHandler (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.prbInvitesProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.battle_control.arena_info.invitations.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.arena_info.invitations — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.arena_info.invitations — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:50Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 88 relationships.
