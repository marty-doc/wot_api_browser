# gui.game_loading.state_machine.states.init_client runtime API

- Module: gui.game_loading.state_machine.states.init_client
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:19Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.init_client

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BaseGroupTickingStates", 
    "ClientInitState", 
    "ClientLoadingSlideState", 
    "ClientLoadingState", 
    "ClientLoadingStubState", 
    "ClientLoadingTransition", 
    "GameLoadingStates", 
    "LogosLoadingState", 
    "LogosShownToClientLoadingStubTransition", 
    "LogosShownToClientLoadingTransition", 
    "StateFlags", 
    "_logger", 
    "client_loading", 
    "client_loading_stub", 
    "loggers", 
    "logos_loading", 
    "transitions", 
    "typing"
  ]
}

### gui.game_loading.state_machine.states.init_client.BaseGroupTickingStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "manualTick"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

### gui.game_loading.state_machine.states.init_client.BaseGroupTickingStates.manualTick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.BaseGroupTickingStates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepNumber"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.ClientInitState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "_clientLoadingState", 
    "_clientLoadingStubState", 
    "_logosLoadingState", 
    "addTransitionToGroupState", 
    "configure"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseGroupTickingStates"
  ]
}

### gui.game_loading.state_machine.states.init_client.ClientInitState._clientLoadingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientInitState"
}

### gui.game_loading.state_machine.states.init_client.ClientInitState._clientLoadingStubState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientInitState"
}

### gui.game_loading.state_machine.states.init_client.ClientInitState._logosLoadingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientInitState"
}

### gui.game_loading.state_machine.states.init_client.ClientInitState.addTransitionToGroupState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientInitState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitionFactory", 
      "target"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.ClientInitState.configure

- Kind: method
- Signature: (self, preferences, logos, clientLoadingImages, milestonesSettings, clientLoadingProgressSetting, clientLoadingViewSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientInitState", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "preferences", 
      "logos", 
      "clientLoadingImages", 
      "milestonesSettings", 
      "clientLoadingProgressSetting", 
      "clientLoadingViewSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/__init__.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.ClientLoadingSlideState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_Node__counter"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.slide.SlideState"
  ]
}

### gui.game_loading.state_machine.states.init_client.ClientLoadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered", 
    "configure", 
    "mainState"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseGroupTickingStates"
  ]
}

### gui.game_loading.state_machine.states.init_client.ClientLoadingState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/client_loading.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.ClientLoadingState.configure

- Kind: method
- Signature: (self, preferences, images, milestonesSettings, progressSetting, viewSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingState", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "preferences", 
      "images", 
      "milestonesSettings", 
      "progressSetting", 
      "viewSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/client_loading.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.ClientLoadingState.mainState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingState"
}

### gui.game_loading.state_machine.states.init_client.ClientLoadingStubState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "_cancelMinDurationTimer", 
    "_fireMinimumDurationEvent", 
    "_minDurationTimerId", 
    "_onEntered", 
    "_onExited", 
    "clear"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.slide.StaticSlideState"
  ]
}

### gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._cancelMinDurationTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingStubState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/client_loading_stub.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._fireMinimumDurationEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingStubState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/client_loading_stub.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingStubState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/client_loading_stub.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingStubState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/client_loading_stub.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.ClientLoadingStubState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingStubState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/client_loading_stub.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.ClientLoadingTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_Node__counter"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.StringEventTransition"
  ]
}

### gui.game_loading.state_machine.states.init_client.GameLoadingStates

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

### gui.game_loading.state_machine.states.init_client.LogosLoadingState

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

### gui.game_loading.state_machine.states.init_client.LogosLoadingState._view

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.LogosLoadingState", 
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

### gui.game_loading.state_machine.states.init_client.LogosLoadingState.lastShownImage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.LogosLoadingState"
}

### gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "_apply", 
    "_condition"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition"
  ]
}

### gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition._apply

- Kind: method
- Signature: (self, event, source, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "event", 
      "source", 
      "target"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/transitions.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition._condition

- Kind: method
- Signature: (self, machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "machine"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/transitions.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "_condition"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition"
  ]
}

### gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingTransition._condition

- Kind: method
- Signature: (self, machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "machine"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/transitions.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.StateFlags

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

### gui.game_loading.state_machine.states.init_client._logger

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

- gui.game_loading.state_machine.states.init_client.BaseGroupTickingStates — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.BaseGroupTickingStates.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.BaseGroupTickingStates — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.ClientInitState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.ClientInitState.addTransitionToGroupState (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientInitState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.ClientInitState.configure (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientInitState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.init_client.ClientInitState._clientLoadingState (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.ClientInitState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.init_client.ClientInitState._clientLoadingStubState (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.ClientInitState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.init_client.ClientInitState._logosLoadingState (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.ClientInitState — INHERITS → gui.game_loading.state_machine.states.base.BaseGroupTickingStates (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.ClientLoadingSlideState — INHERITS → gui.game_loading.state_machine.states.slide.SlideState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.ClientLoadingState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.ClientLoadingState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientLoadingState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.ClientLoadingState.configure (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientLoadingState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.init_client.ClientLoadingState.mainState (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.ClientLoadingState — INHERITS → gui.game_loading.state_machine.states.base.BaseGroupTickingStates (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.ClientLoadingStubState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._cancelMinDurationTimer (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientLoadingStubState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._fireMinimumDurationEvent (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientLoadingStubState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientLoadingStubState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientLoadingStubState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.ClientLoadingStubState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientLoadingStubState — INHERITS → gui.game_loading.state_machine.states.slide.StaticSlideState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.ClientLoadingTransition — INHERITS → frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.GameLoadingStates — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.GameLoadingStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.LogosLoadingState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.LogosLoadingState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.LogosLoadingState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.init_client.LogosLoadingState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.LogosLoadingState — INHERITS → gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition._apply (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition._condition (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition — INHERITS → gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingTransition._condition (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingTransition — INHERITS → gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.init_client — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client — IMPORTS → gui.game_loading.state_machine.states.init_client.client_loading (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client — IMPORTS → gui.game_loading.state_machine.states.init_client.client_loading_stub (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client — IMPORTS → gui.game_loading.state_machine.states.init_client.logos_loading (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client — IMPORTS → gui.game_loading.state_machine.states.init_client.transitions (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:19Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 38 relationships.
