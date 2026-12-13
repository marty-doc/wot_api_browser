# gameplay.machine runtime API

- Module: gameplay.machine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:23Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gameplay.machine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattleReplay", 
    "BattleReplayMachine", 
    "BlockingStateClearObserver", 
    "GameplayStateMachine", 
    "HAS_DEV_RESOURCES", 
    "StateMachine", 
    "_logger", 
    "absolute_import", 
    "create", 
    "logging", 
    "states"
  ]
}

### gameplay.machine.BattleReplayMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "configure"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

### gameplay.machine.BattleReplayMachine.configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.BattleReplayMachine"
}

### gameplay.machine.BlockingStateClearObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gameplay.machine.BlockingStateClearObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.BlockingStateClearObserver"
}

### gameplay.machine.BlockingStateClearObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.BlockingStateClearObserver"
}

### gameplay.machine.BlockingStateClearObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.BlockingStateClearObserver"
}

### gameplay.machine.BlockingStateClearObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.BlockingStateClearObserver"
}

### gameplay.machine.GameplayStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_Node__counter", 
    "configure", 
    "offline", 
    "online", 
    "start"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

### gameplay.machine.GameplayStateMachine.configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.GameplayStateMachine"
}

### gameplay.machine.GameplayStateMachine.offline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.machine.GameplayStateMachine"
}

### gameplay.machine.GameplayStateMachine.online

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.machine.GameplayStateMachine"
}

### gameplay.machine.GameplayStateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.GameplayStateMachine"
}

### gameplay.machine.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gameplay.machine.StateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_StateMachine__acollect", 
    "_StateMachine__collect", 
    "_StateMachine__dcollect", 
    "_StateMachine__enter", 
    "_StateMachine__execute", 
    "_StateMachine__exit", 
    "_StateMachine__history", 
    "_StateMachine__isRunning", 
    "_StateMachine__notify", 
    "_StateMachine__observers", 
    "_StateMachine__pcollect", 
    "_StateMachine__restore", 
    "_StateMachine__select", 
    "_StateMachine__tick", 
    "_entered", 
    "_process", 
    "addState", 
    "connect", 
    "disconnect", 
    "getStateByID", 
    "isMachine", 
    "isRunning", 
    "isStateEntered", 
    "post", 
    "removeState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gameplay.machine.StateMachine._StateMachine__acollect

- Kind: method
- Signature: (self, state, root, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__collect

- Kind: method
- Signature: (self, transition, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__dcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__enter

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__execute

- Kind: method
- Signature: (self, states, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__exit

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__notify

- Kind: method
- Signature: (self, states, flag, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__pcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__restore

- Kind: method
- Signature: (self, history, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__select

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._StateMachine__tick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.connect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.disconnect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.isRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.isStateEntered

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.removeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine.StateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.machine.StateMachine"
}

### gameplay.machine._logger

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

### gameplay.machine.create

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gameplay.machine.BattleReplayMachine — DECLARES_METHOD → gameplay.machine.BattleReplayMachine.configure (Runtime class dictionary)
- gameplay.machine.BattleReplayMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gameplay.machine.BlockingStateClearObserver — DECLARES_METHOD → gameplay.machine.BlockingStateClearObserver.clear (Runtime class dictionary)
- gameplay.machine.BlockingStateClearObserver — DECLARES_METHOD → gameplay.machine.BlockingStateClearObserver.isObservingState (Runtime class dictionary)
- gameplay.machine.BlockingStateClearObserver — DECLARES_METHOD → gameplay.machine.BlockingStateClearObserver.onEnterState (Runtime class dictionary)
- gameplay.machine.BlockingStateClearObserver — DECLARES_METHOD → gameplay.machine.BlockingStateClearObserver.onExitState (Runtime class dictionary)
- gameplay.machine.BlockingStateClearObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gameplay.machine.GameplayStateMachine — DECLARES_METHOD → gameplay.machine.GameplayStateMachine.configure (Runtime class dictionary)
- gameplay.machine.GameplayStateMachine — DECLARES_METHOD → gameplay.machine.GameplayStateMachine.start (Runtime class dictionary)
- gameplay.machine.GameplayStateMachine — DECLARES_PROPERTY → gameplay.machine.GameplayStateMachine.offline (Runtime property descriptor)
- gameplay.machine.GameplayStateMachine — DECLARES_PROPERTY → gameplay.machine.GameplayStateMachine.online (Runtime property descriptor)
- gameplay.machine.GameplayStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine._StateMachine__select (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine._process (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine.addState (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine.connect (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine.disconnect (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine.getStateByID (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine.isMachine (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine.isRunning (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine.isStateEntered (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine.post (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine.removeState (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine.start (Runtime class dictionary)
- gameplay.machine.StateMachine — DECLARES_METHOD → gameplay.machine.StateMachine.stop (Runtime class dictionary)
- gameplay.machine.StateMachine — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.machine — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gameplay.machine — IMPORTS → BattleReplay (Runtime module namespace reference)
- gameplay.machine — IMPORTS → gameplay.states (Runtime module namespace reference)
- gameplay.machine — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:48Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 40 relationships.
- 2026-12-13T12:18:23Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 40 relationships.
