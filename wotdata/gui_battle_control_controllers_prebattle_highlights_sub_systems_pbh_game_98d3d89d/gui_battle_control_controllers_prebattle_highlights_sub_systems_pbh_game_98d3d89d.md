# gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer runtime API

- Module: gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:27Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BasePbhSubSystem", 
    "BaseStateObserver", 
    "GameplayStateID", 
    "IGameplayLogic", 
    "PbhGameLogicObserver", 
    "PlayerEventID", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "logging", 
    "typing"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.ARENA_PERIOD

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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem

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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.startFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.stopFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.GameplayStateID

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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic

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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic", 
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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_PbhGameLogicObserver__gameplayLogic", 
    "_PbhGameLogicObserver__onArenaPeriodChange", 
    "_PbhGameLogicObserver__tryCallReadyCallback", 
    "clear", 
    "isObservingState", 
    "isReady", 
    "onEnterState", 
    "postPbhEnd", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem", 
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver._PbhGameLogicObserver__onArenaPeriodChange

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_gamelogic_observer.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver._PbhGameLogicObserver__tryCallReadyCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_gamelogic_observer.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_gamelogic_observer.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_gamelogic_observer.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_gamelogic_observer.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_gamelogic_observer.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.postPbhEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_gamelogic_observer.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.startFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_gamelogic_observer.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.stopFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_gamelogic_observer.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_gamelogic_observer.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_gamelogic_observer.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PlayerEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACCOUNT_BECOME_NON_PLAYER", 
    "ACCOUNT_BECOME_PLAYER", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ARENA_LOADING", 
    "AVATAR_BECOME_NON_PLAYER", 
    "AVATAR_BECOME_PLAYER", 
    "AVATAR_SHOW_GUI", 
    "BATTLE_START", 
    "NON_PLAYER_BECOME_PLAYER", 
    "PREBATTLE_HIGHLIGHTS_START", 
    "PREBATTLE_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer._logger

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

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.GameplayStateID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.tick (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver._PbhGameLogicObserver__onArenaPeriodChange (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver._PbhGameLogicObserver__tryCallReadyCallback (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.isObservingState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.onEnterState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.postPbhEnd (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver — DECLARES_METHOD → gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver — INHERITS → gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PlayerEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:27Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 49 relationships.
