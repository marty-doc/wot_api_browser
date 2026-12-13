# gui.game_loading.state_machine.states.idle runtime API

- Module: gui.game_loading.state_machine.states.idle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:19Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.idle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseState", 
    "GameLoadingStates", 
    "IdleState", 
    "LOADING_VIEW_FADE_OUT_DURATION", 
    "StateFlags", 
    "_logger", 
    "game_loading_bindings", 
    "loggers"
  ]
}

### gui.game_loading.state_machine.states.idle.BaseState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_onEntered", 
    "_onExited", 
    "_releaseWaiting", 
    "_resetWaiting", 
    "_waiting", 
    "clear", 
    "initWaiting", 
    "wait"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.game_loading.state_machine.states.idle.BaseState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

### gui.game_loading.state_machine.states.idle.BaseState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

### gui.game_loading.state_machine.states.idle.BaseState._releaseWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

### gui.game_loading.state_machine.states.idle.BaseState._resetWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

### gui.game_loading.state_machine.states.idle.BaseState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

### gui.game_loading.state_machine.states.idle.BaseState.initWaiting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

### gui.game_loading.state_machine.states.idle.BaseState.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

### gui.game_loading.state_machine.states.idle.GameLoadingStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "CLIENT_INIT", 
    "CLIENT_INIT_LOADING", 
    "CLIENT_INIT_LOADING_PROGRESS", 
    "CLIENT_INIT_LOADING_SLIDE", 
    "CLIENT_INIT_LOADING_STATUS", 
    "CLIENT_INIT_LOADING_STUB", 
    "CLIENT_INIT_LOGOS", 
    "IDLE", 
    "LOGIN_SCREEN", 
    "PLAYER_LOADING", 
    "PLAYER_LOADING_PROGRESS", 
    "PLAYER_LOADING_SLIDE", 
    "PLAYER_LOADING_STATUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.game_loading.state_machine.states.idle.IdleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

### gui.game_loading.state_machine.states.idle.IdleState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.idle.IdleState"
}

### gui.game_loading.state_machine.states.idle.LOADING_VIEW_FADE_OUT_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_loading.state_machine.states.idle.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.states.idle._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.state_machine.states.idle.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.idle.BaseState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.idle.BaseState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.idle.BaseState._releaseWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.idle.BaseState._resetWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.idle.BaseState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.idle.BaseState.initWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState — DECLARES_METHOD → gui.game_loading.state_machine.states.idle.BaseState.wait (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.game_loading.state_machine.states.idle.GameLoadingStates — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.idle.GameLoadingStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.idle.IdleState — DECLARES_METHOD → gui.game_loading.state_machine.states.idle.IdleState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.IdleState — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.idle.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.idle — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.idle — IMPORTS → game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.idle — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:46:22Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 16 relationships.
