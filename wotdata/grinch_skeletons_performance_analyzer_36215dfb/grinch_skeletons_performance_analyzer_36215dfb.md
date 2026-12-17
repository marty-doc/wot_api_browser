# grinch.skeletons.performance_analyzer runtime API

- Module: grinch.skeletons.performance_analyzer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:50Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### grinch.skeletons.performance_analyzer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT_PERFORMANCE_GROUP_LIMITS", 
    "HARDWARE_SCORE_PARAMS", 
    "IGameController", 
    "IPerformanceAnalyzer", 
    "IntEnum", 
    "LimitType", 
    "PerformanceGroup", 
    "absolute_import", 
    "typing"
  ]
}

### grinch.skeletons.performance_analyzer.HARDWARE_SCORE_PARAMS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MAX_PARAMS", 
    "PARAM_CPU_CORES", 
    "PARAM_CPU_SCORE", 
    "PARAM_GPU_MEMORY", 
    "PARAM_GPU_SCORE", 
    "PARAM_GPU_SHARED", 
    "PARAM_RAM", 
    "PARAM_VIRTUAL_MEMORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.skeletons.performance_analyzer.IGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.skeletons.performance_analyzer.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.skeletons.performance_analyzer.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.skeletons.performance_analyzer.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.skeletons.performance_analyzer.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.skeletons.performance_analyzer.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.skeletons.performance_analyzer.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.skeletons.performance_analyzer.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.skeletons.performance_analyzer.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.skeletons.performance_analyzer.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.skeletons.performance_analyzer.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.skeletons.performance_analyzer.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.skeletons.performance_analyzer.IGameController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.skeletons.performance_analyzer.IPerformanceAnalyzer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getPerformanceGroup"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.skeletons.performance_analyzer.IPerformanceAnalyzer.getPerformanceGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.skeletons.performance_analyzer.IPerformanceAnalyzer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupLimitMap", 
      "defaultGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "grinch/scripts/client/grinch/skeletons/performance_analyzer.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.skeletons.performance_analyzer.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### grinch.skeletons.performance_analyzer.LimitType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HARDWARE_PARAMS", 
    "SYSTEM_DATA", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch.skeletons.performance_analyzer.PerformanceGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK", 
    "VERY_HIGH_RISK"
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

- grinch.skeletons.performance_analyzer.HARDWARE_SCORE_PARAMS — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.skeletons.performance_analyzer.IGameController — DECLARES_METHOD → grinch.skeletons.performance_analyzer.IGameController.fini (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController — DECLARES_METHOD → grinch.skeletons.performance_analyzer.IGameController.init (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController — DECLARES_METHOD → grinch.skeletons.performance_analyzer.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController — DECLARES_METHOD → grinch.skeletons.performance_analyzer.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController — DECLARES_METHOD → grinch.skeletons.performance_analyzer.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController — DECLARES_METHOD → grinch.skeletons.performance_analyzer.IGameController.onConnected (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController — DECLARES_METHOD → grinch.skeletons.performance_analyzer.IGameController.onDisconnected (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController — DECLARES_METHOD → grinch.skeletons.performance_analyzer.IGameController.onLobbyInited (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController — DECLARES_METHOD → grinch.skeletons.performance_analyzer.IGameController.onLobbyStarted (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController — DECLARES_METHOD → grinch.skeletons.performance_analyzer.IGameController.onServerReplayEntering (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController — DECLARES_METHOD → grinch.skeletons.performance_analyzer.IGameController.onServerReplayExiting (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.skeletons.performance_analyzer.IPerformanceAnalyzer — DECLARES_METHOD → grinch.skeletons.performance_analyzer.IPerformanceAnalyzer.getPerformanceGroup (Runtime class dictionary)
- grinch.skeletons.performance_analyzer.IPerformanceAnalyzer — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.skeletons.performance_analyzer.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- grinch.skeletons.performance_analyzer.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.skeletons.performance_analyzer.LimitType — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch.skeletons.performance_analyzer.PerformanceGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.skeletons.performance_analyzer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:50Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 20 relationships.
