# gui.prebattle_hints.controller runtime API

- Module: gui.prebattle_hints.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:12Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### gui.prebattle_hints.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BaseHintModel", 
    "DefaultControlStrategy", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GameplayStateID", 
    "IBattleSessionProvider", 
    "IGameplayLogic", 
    "IPrebattleHintsControlStrategy", 
    "IPrebattleHintsController", 
    "PrebattleHintsController", 
    "SoftException", 
    "_logger", 
    "configSchema", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getInstance", 
    "getLogger", 
    "importlib", 
    "random", 
    "showPrebattleHintsWindow", 
    "typing"
  ]
}

### gui.prebattle_hints.controller.BaseHintModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_VIEW_CLASS_DELIMITER", 
    "_reprArgs", 
    "hintType", 
    "isEnabledFor", 
    "splitViewClass", 
    "viewClass"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.prebattle_hints.controller.BaseHintModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.BaseHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.BaseHintModel.isEnabledFor

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.BaseHintModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.BaseHintModel.splitViewClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.BaseHintModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.DefaultControlStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getHintToShow", 
    "hasHintToShow", 
    "onShowHintsWindowSuccess"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
  ]
}

### gui.prebattle_hints.controller.DefaultControlStrategy.getHintToShow

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.DefaultControlStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.DefaultControlStrategy.hasHintToShow

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.DefaultControlStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.DefaultControlStrategy.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.DefaultControlStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.EVENT_BUS_SCOPE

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

### gui.prebattle_hints.controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.prebattle_hints.controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.GameplayStateID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ACCOUNT", 
    "ACCOUNT_ENTERING", 
    "ACCOUNT_EXITING", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ENTERING", 
    "AVATAR_EXITING", 
    "AVATAR_SHOW_GUI", 
    "BATTLE", 
    "BATTLE_REPLAY", 
    "BATTLE_REPLAY_FINISHED", 
    "BATTLE_REPLAY_LOADING", 
    "BATTLE_REPLAY_NEXT", 
    "BATTLE_REPLAY_PLAYING", 
    "BATTLE_REPLAY_REWIND", 
    "BATTLE_REPLAY_STARTING", 
    "BATTLE_REPLAY_VERSION_DIFFERS", 
    "LOGIN", 
    "OFFLINE", 
    "ONLINE", 
    "PREBATTLE", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_LOADING", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING", 
    "SYNCHRONIZATION", 
    "WAITING_MAIN_LOOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prebattle_hints.controller.IBattleSessionProvider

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

### gui.prebattle_hints.controller.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

### gui.prebattle_hints.controller.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

### gui.prebattle_hints.controller.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

### gui.prebattle_hints.controller.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

### gui.prebattle_hints.controller.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

### gui.prebattle_hints.controller.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

### gui.prebattle_hints.controller.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider", 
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

### gui.prebattle_hints.controller.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prebattle_hints.controller.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameplayStateIDs", 
      "observerLifetimeObj", 
      "enterFn", 
      "exitFn"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IPrebattleHintsControlStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getHintToShow", 
    "hasHintToShow", 
    "onShowHintsWindowSuccess"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.getHintToShow

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsControlStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.hasHintToShow

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsControlStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsControlStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IPrebattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addControlStrategy", 
    "fini", 
    "isEnabled", 
    "isEnabledForCurrentBattleSession", 
    "onShowHintsWindowSuccess", 
    "removeControlStrategy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prebattle_hints.controller.IPrebattleHintsController.addControlStrategy

- Kind: method
- Signature: (self, arenaBonusType, strategy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaBonusType", 
      "strategy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IPrebattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IPrebattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IPrebattleHintsController.isEnabledForCurrentBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IPrebattleHintsController.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.IPrebattleHintsController.removeControlStrategy

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.PrebattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PrebattleHintsController__gameplayLogic", 
    "_PrebattleHintsController__getControlStrategy", 
    "_PrebattleHintsController__handleBattleLoading", 
    "_PrebattleHintsController__onBattleSessionStart", 
    "_PrebattleHintsController__onBattleSessionStop", 
    "_PrebattleHintsController__sessionProvider", 
    "_PrebattleHintsController__showHintsWindow", 
    "addControlStrategy", 
    "fini", 
    "isEnabled", 
    "isEnabledForCurrentBattleSession", 
    "onShowHintsWindowSuccess", 
    "removeControlStrategy"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
  ]
}

### gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__getControlStrategy

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__handleBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__onBattleSessionStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__onBattleSessionStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__showHintsWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.PrebattleHintsController.addControlStrategy

- Kind: method
- Signature: (self, arenaBonusType, strategy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaBonusType", 
      "strategy"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.PrebattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.PrebattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.PrebattleHintsController.isEnabledForCurrentBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.PrebattleHintsController.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.PrebattleHintsController.removeControlStrategy

- Kind: method
- Signature: (self, arenaBonusTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusTypes"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prebattle_hints/controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.SoftException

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

### gui.prebattle_hints.controller._logger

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

### gui.prebattle_hints.controller.getInstance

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
    "filename": "scripts/common/hints_common/prebattle/manager.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.getLogger

- Kind: function
- Signature: (name=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prebattle_hints.controller.showPrebattleHintsWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "hintModel", 
      "hintsViewClass"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2784, 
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

- gui.prebattle_hints.controller.BaseHintModel — DECLARES_METHOD → gui.prebattle_hints.controller.BaseHintModel._reprArgs (Runtime class dictionary)
- gui.prebattle_hints.controller.BaseHintModel — DECLARES_METHOD → gui.prebattle_hints.controller.BaseHintModel.isEnabledFor (Runtime class dictionary)
- gui.prebattle_hints.controller.BaseHintModel — DECLARES_METHOD → gui.prebattle_hints.controller.BaseHintModel.splitViewClass (Runtime class dictionary)
- gui.prebattle_hints.controller.BaseHintModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.prebattle_hints.controller.DefaultControlStrategy — DECLARES_METHOD → gui.prebattle_hints.controller.DefaultControlStrategy.getHintToShow (Runtime class dictionary)
- gui.prebattle_hints.controller.DefaultControlStrategy — DECLARES_METHOD → gui.prebattle_hints.controller.DefaultControlStrategy.hasHintToShow (Runtime class dictionary)
- gui.prebattle_hints.controller.DefaultControlStrategy — DECLARES_METHOD → gui.prebattle_hints.controller.DefaultControlStrategy.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.controller.DefaultControlStrategy — INHERITS → skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy (Runtime class __bases__)
- gui.prebattle_hints.controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.controller.Event — DECLARES_METHOD → gui.prebattle_hints.controller.Event.clear (Runtime class dictionary)
- gui.prebattle_hints.controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.prebattle_hints.controller.GameplayStateID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_METHOD → gui.prebattle_hints.controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.prebattle_hints.controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.prebattle_hints.controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.prebattle_hints.controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.prebattle_hints.controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.prebattle_hints.controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.prebattle_hints.controller.IBattleSessionProvider — DECLARES_PROPERTY → gui.prebattle_hints.controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.prebattle_hints.controller.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.start (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.stop (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — DECLARES_METHOD → gui.prebattle_hints.controller.IGameplayLogic.tick (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.controller.IPrebattleHintsControlStrategy — DECLARES_METHOD → gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.getHintToShow (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsControlStrategy — DECLARES_METHOD → gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.hasHintToShow (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsControlStrategy — DECLARES_METHOD → gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsControlStrategy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.controller.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.IPrebattleHintsController.addControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.IPrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.IPrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.IPrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.IPrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.IPrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.controller.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__getControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__handleBattleLoading (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__onBattleSessionStart (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__onBattleSessionStop (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__showHintsWindow (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.PrebattleHintsController.addControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.PrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.PrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.PrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.PrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController — DECLARES_METHOD → gui.prebattle_hints.controller.PrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController — INHERITS → skeletons.gui.prebattle_hints.controller.IPrebattleHintsController (Runtime class __bases__)
- gui.prebattle_hints.controller.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.prebattle_hints.controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.prebattle_hints.controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.prebattle_hints.controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prebattle_hints.controller — IMPORTS → importlib (Runtime module namespace reference)
- gui.prebattle_hints.controller — IMPORTS → random (Runtime module namespace reference)
- gui.prebattle_hints.controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:12Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 94 relationships.
