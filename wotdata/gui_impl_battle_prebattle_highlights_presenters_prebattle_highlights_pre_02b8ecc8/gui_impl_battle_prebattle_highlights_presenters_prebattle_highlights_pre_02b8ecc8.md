# gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter runtime API

- Module: gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:04Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IBattleSessionProvider", 
    "PrebattleHighlightsPresenter", 
    "StatisticsSubPresenter", 
    "SubModelPresenter", 
    "VehicleMarkersSubPresenter", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "weakref"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider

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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider", 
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

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PrebattleHighlightsPresenter__onStartPbhStage", 
    "_PrebattleHighlightsPresenter__sessionProvider", 
    "_getEvents", 
    "addSubPresenter", 
    "finalize", 
    "packModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter._PrebattleHighlightsPresenter__onStartPbhStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/prebattle_highlights_presenter.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/prebattle_highlights_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPresenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subPresenter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/prebattle_highlights_presenter.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/prebattle_highlights_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter.packModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/prebattle_highlights_presenter.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.StatisticsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StatisticsSubPresenter__sessionProvider", 
    "packModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.StatisticsSubPresenter.packModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.StatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/statistics_sub_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleMarkersSubPresenter__initMarkers", 
    "_VehicleMarkersSubPresenter__sessionProvider", 
    "_VehicleMarkersSubPresenter__setPlayerInfo", 
    "_VehicleMarkersSubPresenter__setPrestigeInfo", 
    "_VehicleMarkersSubPresenter__setVehicleInfo", 
    "finalize", 
    "packModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__initMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/vehicle_markers_sub_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPlayerInfo

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/vehicle_markers_sub_presenter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPrestigeInfo

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/vehicle_markers_sub_presenter.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setVehicleInfo

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/vehicle_markers_sub_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/vehicle_markers_sub_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter.packModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/prebattle_highlights/presenters/vehicle_markers_sub_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter._PrebattleHighlightsPresenter__onStartPbhStage (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter._getEvents (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter.addSubPresenter (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter.packModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.PrebattleHighlightsPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.StatisticsSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.StatisticsSubPresenter.packModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.StatisticsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__initMarkers (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPlayerInfo (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setPrestigeInfo (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter._VehicleMarkersSubPresenter__setVehicleInfo (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter.packModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter.VehicleMarkersSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.prebattle_highlights_presenter — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:04Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 69 relationships.
