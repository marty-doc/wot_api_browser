# gui.game_loading.state_machine.states.init_client.client_loading_stub runtime API

- Module: gui.game_loading.state_machine.states.init_client.client_loading_stub
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:20Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.init_client.client_loading_stub

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "ClientLoadingStubState", 
    "GameLoadingStates", 
    "ImageViewSettingsModel", 
    "MS_IN_SECOND", 
    "StaticSlideState", 
    "_logger", 
    "game_loading_bindings", 
    "loggers", 
    "safeCancelCallback", 
    "typing"
  ]
}

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState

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

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._cancelMinDurationTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState", 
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

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._fireMinimumDurationEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState", 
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

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState", 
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

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState", 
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

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState", 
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

### gui.game_loading.state_machine.states.init_client.client_loading_stub.GameLoadingStates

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

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ImageViewSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ageRatingPath", 
    "contentState", 
    "info", 
    "minimalDuration", 
    "showSmallLogo", 
    "showVfx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.states.init_client.client_loading_stub.MS_IN_SECOND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_image", 
    "_imageViewSettings", 
    "_images", 
    "_onEntered", 
    "_onExited", 
    "lastShownImage", 
    "setImage", 
    "timeLeft"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

### gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState.lastShownImage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState"
}

### gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState.setImage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "image"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState"
}

### gui.game_loading.state_machine.states.init_client.client_loading_stub._logger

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

### gui.game_loading.state_machine.states.init_client.client_loading_stub.safeCancelCallback

- Kind: function
- Signature: (callbackID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callbackID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 90, 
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

- gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._cancelMinDurationTimer (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._fireMinimumDurationEvent (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState — INHERITS → gui.game_loading.state_machine.states.slide.StaticSlideState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.GameLoadingStates — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.GameLoadingStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.ImageViewSettingsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState.setImage (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState.timeLeft (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading_stub — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.init_client.client_loading_stub — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.client_loading_stub — IMPORTS → game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.client_loading_stub — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.client_loading_stub — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:20Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 20 relationships.
