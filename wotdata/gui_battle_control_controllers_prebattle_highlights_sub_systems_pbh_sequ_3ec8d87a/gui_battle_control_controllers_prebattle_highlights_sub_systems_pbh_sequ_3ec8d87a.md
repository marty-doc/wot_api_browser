# gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler runtime API

- Module: gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:28Z
- Symbols: 142
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BasePbhSubSystem", 
    "CGF", 
    "EMPTY_SEQUENCE_LAYER_VALUE", 
    "EVENT_BUS_SCOPE", 
    "EXCLUDED_LAYERS", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "OrderedDict", 
    "PREBATTLE_SEQUENCE_EVENT_NAMES", 
    "PbhSequenceHandler", 
    "PetSystemEvent", 
    "PetTrigger", 
    "PrebattleEvent", 
    "Sequence", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "getPbhPrefabGo", 
    "getSpaceID", 
    "iteritems", 
    "logging", 
    "sequenceSubscribe", 
    "timeUntilEndOfPeriod", 
    "typing"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "isReady", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.startFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.stopFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/base_sub_system.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.EVENT_BUS_SCOPE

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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider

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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PREBATTLE_SEQUENCE_EVENT_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ON_ANIMATION", 
    "ON_FOCUS_CAMERA_0", 
    "ON_FOCUS_CAMERA_1", 
    "ON_FOCUS_CAMERA_2", 
    "ON_PBH_ENDS", 
    "ON_PET_HIGHLIGHT_ANIM", 
    "ON_START_PBH_STAGE"
  ], 
  "bases": []
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_PbhSequenceHandler__handleAnimationEvent", 
    "_PbhSequenceHandler__handlePbhEndsEvent", 
    "_PbhSequenceHandler__handlePbhPetHighlightAnim", 
    "_PbhSequenceHandler__handleStartPbhStageEvent", 
    "_PbhSequenceHandler__lobbyContext", 
    "_PbhSequenceHandler__notifyAnimationEnded", 
    "_PbhSequenceHandler__sessionProvider", 
    "clear", 
    "getSequenceData", 
    "getSequenceLayerInfo", 
    "isReady", 
    "prepareSequences", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handleAnimationEvent

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handlePbhEndsEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handlePbhPetHighlightAnim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handleStartPbhStageEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__notifyAnimationEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.getSequenceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.getSequenceLayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.prepareSequences

- Kind: method
- Signature: (self, go, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "go", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.startFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.stopFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_sequence_handler.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PetSystemEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_SEEN_SYNERGY_LEVEL_UPDATED", 
    "MEDAL_ANIMATION_SHOW", 
    "PET_OBJECT_PRESENTER_CLOSING", 
    "PET_OBJECT_PRESENTER_LOADING", 
    "PET_SEQUENCE", 
    "SEEN_IN_STORAGE_PET_IDS_UPDATED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PetTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "FIRST_CLICK", 
    "FROM_EVENT_SCREEN", 
    "FROM_STORAGE", 
    "LOGIN", 
    "MEDAL", 
    "PBH_HIGHLIGHT", 
    "TO_EVENT_SCREEN", 
    "TO_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PrebattleEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ANIMATION_ENDED", 
    "ANIMATION_STARTED", 
    "NOT_SWITCHED", 
    "SWITCHED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "DEFAULT_LAYER_IDX", 
    "Paused", 
    "Running", 
    "State", 
    "Stopped", 
    "TRANSITION_LAYER_IDX", 
    "TRANSITION_LAYER_NAME", 
    "activeLayerIdx", 
    "activeLayerName", 
    "addPauseReaction", 
    "addStartReaction", 
    "addStopReaction", 
    "duration", 
    "getDurationByLayerName", 
    "layerNames", 
    "pause", 
    "removePauseReaction", 
    "removeStartReaction", 
    "removeStopReaction", 
    "requestLayerChange", 
    "requestLayerChangeByName", 
    "requestTime", 
    "speed", 
    "start", 
    "state", 
    "stop", 
    "syncSubSequences", 
    "time", 
    "transition"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.activeLayerIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.activeLayerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.addPauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addPauseReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.addStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStartReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.addStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addStopReaction(self: GenericComponents.Sequence, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.getDurationByLayerName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDurationByLayerName(self: GenericComponents.Sequence, arg0: unicode) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.layerNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.pause

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pause(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pause(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.removePauseReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removePauseReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.removeStartReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeStartReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.removeStopReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeStopReaction(self: GenericComponents.Sequence, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.requestLayerChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestLayerChange(self: GenericComponents.Sequence, requestedLayerIdx: int, transitionTime: float = 0.0, keyType: GenericComponents.SequenceKeyType = SequenceKeyType.Linear) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.requestLayerChangeByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestLayerChangeByName(self: GenericComponents.Sequence, layerName: unicode, transitionTime: float = 0.0) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.requestTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestTime(self: GenericComponents.Sequence, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestTime(self: GenericComponents.Sequence, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.speed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.syncSubSequences

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

syncSubSequences(self: GenericComponents.Sequence) -> None


Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "syncSubSequences(self: GenericComponents.Sequence) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.transition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence"
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler._logger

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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.getPbhPrefabGo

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
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/pbh_helpers.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.getSpaceID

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
    "filename": "scripts/client/gui/battle_control/avatar_getter.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.sequenceSubscribe

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sequenceSubscribe(arg0: int, arg1: unicode, arg2: Callable[[], None]) -> None


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "sequenceSubscribe(arg0: int, arg1: unicode, arg2: Callable[[], None]) -> None\n", 
    "kind": "native_callable"
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.timeUntilEndOfPeriod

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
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

- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.BasePbhSubSystem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.copy (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.fromkeys (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.items (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.iteritems (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.iterkeys (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.itervalues (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.keys (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.move_to_end (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.pop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.popitem (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.setdefault (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.update (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict.values (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handleAnimationEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handlePbhEndsEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handlePbhPetHighlightAnim (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__handleStartPbhStageEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler._PbhSequenceHandler__notifyAnimationEnded (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.getSequenceData (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.getSequenceLayerInfo (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.prepareSequences (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PbhSequenceHandler — INHERITS → gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PetSystemEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PetTrigger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.PrebattleEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.addPauseReaction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.addStartReaction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.addStopReaction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.getDurationByLayerName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.pause (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.removePauseReaction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.removeStartReaction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.removeStopReaction (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.requestLayerChange (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.requestLayerChangeByName (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.requestTime (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.syncSubSequences (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.activeLayerIdx (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.activeLayerName (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.duration (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.layerNames (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.speed (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.state (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.time (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — DECLARES_PROPERTY → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence.transition (Runtime property descriptor)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler.Sequence — INHERITS → CGF.IComponent (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler — IMPORTS → CGF (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_sequence_handler — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:28Z | runtime_introspection | Read-only REPL inventory: 142 symbols and 140 relationships.
