# gui.game_loading.state_machine.states.login_screen runtime API

- Module: gui.game_loading.state_machine.states.login_screen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:21Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.login_screen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GameLoadingStates", 
    "ImageViewSettingsModel", 
    "LoginScreenState", 
    "StateFlags", 
    "StaticSlideState", 
    "game_loading_bindings", 
    "typing"
  ]
}

### gui.game_loading.state_machine.states.login_screen.GameLoadingStates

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

### gui.game_loading.state_machine.states.login_screen.ImageViewSettingsModel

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

### gui.game_loading.state_machine.states.login_screen.LoginScreenState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "_nextSlideDuration", 
    "_onEntered", 
    "nextSlideDuration"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.slide.StaticSlideState"
  ]
}

### gui.game_loading.state_machine.states.login_screen.LoginScreenState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.login_screen.LoginScreenState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/login_screen.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.login_screen.LoginScreenState.nextSlideDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.login_screen.LoginScreenState"
}

### gui.game_loading.state_machine.states.login_screen.StateFlags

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

### gui.game_loading.state_machine.states.login_screen.StaticSlideState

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

### gui.game_loading.state_machine.states.login_screen.StaticSlideState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.login_screen.StaticSlideState", 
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

### gui.game_loading.state_machine.states.login_screen.StaticSlideState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.login_screen.StaticSlideState", 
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

### gui.game_loading.state_machine.states.login_screen.StaticSlideState.lastShownImage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.login_screen.StaticSlideState"
}

### gui.game_loading.state_machine.states.login_screen.StaticSlideState.setImage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.login_screen.StaticSlideState", 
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

### gui.game_loading.state_machine.states.login_screen.StaticSlideState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.login_screen.StaticSlideState"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.state_machine.states.login_screen.GameLoadingStates — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.login_screen.GameLoadingStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.login_screen.ImageViewSettingsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.login_screen.LoginScreenState — DECLARES_METHOD → gui.game_loading.state_machine.states.login_screen.LoginScreenState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.login_screen.LoginScreenState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.login_screen.LoginScreenState.nextSlideDuration (Runtime property descriptor)
- gui.game_loading.state_machine.states.login_screen.LoginScreenState — INHERITS → gui.game_loading.state_machine.states.slide.StaticSlideState (Runtime class __bases__)
- gui.game_loading.state_machine.states.login_screen.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.login_screen.StaticSlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.login_screen.StaticSlideState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.login_screen.StaticSlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.login_screen.StaticSlideState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.login_screen.StaticSlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.login_screen.StaticSlideState.setImage (Runtime class dictionary)
- gui.game_loading.state_machine.states.login_screen.StaticSlideState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.login_screen.StaticSlideState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.login_screen.StaticSlideState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.login_screen.StaticSlideState.timeLeft (Runtime property descriptor)
- gui.game_loading.state_machine.states.login_screen.StaticSlideState — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.login_screen — IMPORTS → game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.login_screen — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:21Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 15 relationships.
