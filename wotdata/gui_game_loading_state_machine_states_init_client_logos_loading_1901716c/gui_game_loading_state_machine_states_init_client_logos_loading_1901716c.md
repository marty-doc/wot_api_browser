# gui.game_loading.state_machine.states.init_client.logos_loading runtime API

- Module: gui.game_loading.state_machine.states.init_client.logos_loading
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:20Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.init_client.logos_loading

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseViewResourcesTickingState", 
    "GameLoadingStates", 
    "GameLoadingStatesEvents", 
    "LogosLoadingState", 
    "R", 
    "StateFlags", 
    "StringEvent", 
    "TickingMode", 
    "_logger", 
    "backport", 
    "game_loading_bindings", 
    "getFullClientVersion", 
    "loggers", 
    "typing"
  ]
}

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_beforeView", 
    "_minDurationEventTime", 
    "_onMinDurationTimeReached", 
    "_overriddenViewTime", 
    "_resources", 
    "_selectResource", 
    "_stop", 
    "_task", 
    "_view"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseTickingState"
  ]
}

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._beforeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._onMinDurationTimeReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._selectResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._task

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._view

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "IDLE", 
    "LOGIN_SCREEN", 
    "LOGOS_SHOWN", 
    "PLAYER_LOADING", 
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

### gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "_ageRatingPath", 
    "_view", 
    "lastShownImage"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
  ]
}

### gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState._view

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/logos_loading.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState.lastShownImage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState"
}

### gui.game_loading.state_machine.states.init_client.logos_loading.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.game_loading.state_machine.states.init_client.logos_loading.StringEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### gui.game_loading.state_machine.states.init_client.logos_loading.StringEvent.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.StringEvent"
}

### gui.game_loading.state_machine.states.init_client.logos_loading.TickingMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOTH", 
    "MANUAL", 
    "SELF_TICKING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.game_loading.state_machine.states.init_client.logos_loading._logger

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

### gui.game_loading.state_machine.states.init_client.logos_loading.getFullClientVersion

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 149, 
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

- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._beforeView (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._onMinDurationTimeReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._selectResource (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState — INHERITS → gui.game_loading.state_machine.states.base.BaseTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStatesEvents — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStatesEvents — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStates — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState — INHERITS → gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.StringEvent — DECLARES_PROPERTY → gui.game_loading.state_machine.states.init_client.logos_loading.StringEvent.token (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.logos_loading.StringEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.TickingMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.init_client.logos_loading — IMPORTS → game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.logos_loading — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.logos_loading — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.logos_loading — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:20Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 23 relationships.
