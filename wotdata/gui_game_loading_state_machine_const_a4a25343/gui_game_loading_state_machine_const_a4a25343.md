# gui.game_loading.state_machine.const runtime API

- Module: gui.game_loading.state_machine.const
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:15Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.const

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ContentState", 
    "DEFAULT_LOGIN_NEXT_SLIDE_DURATION", 
    "DEFAULT_LOGIN_STATUS_MIN_SHOW_TIME_SEC", 
    "DEFAULT_SLIDE_DURATION", 
    "DEFAULT_SLIDE_TRANSITION_DURATION", 
    "DEFAULT_WAITING_TIMEOUT", 
    "GameLoadingStates", 
    "GameLoadingStatesEvents", 
    "LOADING_VIEW_FADE_OUT_DURATION", 
    "MINIMUM_PLAYER_LOADING_PROGRESS_BAR_MAX_VALUE", 
    "TickingMode", 
    "enum", 
    "typing"
  ]
}

### gui.game_loading.state_machine.const.ContentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INVISIBLE", 
    "VISIBLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "values"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.game_loading.state_machine.const.ContentState.values

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.const.ContentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/const.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.const.DEFAULT_LOGIN_NEXT_SLIDE_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.state_machine.const.DEFAULT_LOGIN_STATUS_MIN_SHOW_TIME_SEC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.state_machine.const.DEFAULT_SLIDE_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.state_machine.const.DEFAULT_SLIDE_TRANSITION_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_loading.state_machine.const.DEFAULT_WAITING_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_loading.state_machine.const.GameLoadingStates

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

### gui.game_loading.state_machine.const.GameLoadingStatesEvents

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

### gui.game_loading.state_machine.const.LOADING_VIEW_FADE_OUT_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_loading.state_machine.const.MINIMUM_PLAYER_LOADING_PROGRESS_BAR_MAX_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.state_machine.const.TickingMode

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.state_machine.const.ContentState — DECLARES_METHOD → gui.game_loading.state_machine.const.ContentState.values (Runtime class dictionary)
- gui.game_loading.state_machine.const.ContentState — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.const.GameLoadingStatesEvents — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.const.GameLoadingStatesEvents — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.const.GameLoadingStates — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.const.GameLoadingStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.const.TickingMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.const — IMPORTS → enum (Runtime module namespace reference)
- gui.game_loading.state_machine.const — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:15Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 9 relationships.
