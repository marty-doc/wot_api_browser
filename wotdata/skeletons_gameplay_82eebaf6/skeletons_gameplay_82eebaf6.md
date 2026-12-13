# skeletons.gameplay runtime API

- Module: skeletons.gameplay
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:58Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### skeletons.gameplay

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "GameplayStateID", 
    "IGameplayLogic", 
    "OfflineEventID", 
    "PlayerEventID", 
    "ReplayEventID"
  ]
}

### skeletons.gameplay.GameplayStateID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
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

### skeletons.gameplay.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### skeletons.gameplay.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

### skeletons.gameplay.OfflineEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "MAIN_LOOP_INITIALIZED", 
    "SYNCHRONIZED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gameplay.PlayerEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### skeletons.gameplay.ReplayEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "REPLAY_FINISHED", 
    "REPLAY_NEXT", 
    "REPLAY_REWIND", 
    "REPLAY_VERSION_CONFIRMATION", 
    "REPLAY_VERSION_CONFIRMED", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING"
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

- skeletons.gameplay.GameplayStateID — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.addStateObserver (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.postStateEvent (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.quitFromGame (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.start (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.stop (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — DECLARES_METHOD → skeletons.gameplay.IGameplayLogic.tick (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gameplay.OfflineEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gameplay.PlayerEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gameplay.ReplayEventID — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:58Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
