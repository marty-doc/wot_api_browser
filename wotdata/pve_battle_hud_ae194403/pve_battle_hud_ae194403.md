# pve_battle_hud runtime API

- Module: pve_battle_hud
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:30Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### pve_battle_hud

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Logger", 
    "PVE_HUD_LOGGER_NAME", 
    "PrimaryObjectiveState", 
    "ProgressCounterState", 
    "SecondaryObjectiveState", 
    "WidgetType", 
    "absolute_import", 
    "enum", 
    "getPveHudLogger", 
    "logging"
  ]
}

### pve_battle_hud.Logger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_log", 
    "addHandler", 
    "callHandlers", 
    "critical", 
    "debug", 
    "error", 
    "exception", 
    "fatal", 
    "findCaller", 
    "getChild", 
    "getEffectiveLevel", 
    "handle", 
    "info", 
    "isEnabledFor", 
    "log", 
    "makeRecord", 
    "manager", 
    "removeHandler", 
    "root", 
    "setLevel", 
    "warn", 
    "warning"
  ], 
  "bases": [
    "logging.Filterer"
  ]
}

### pve_battle_hud.Logger._log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "level", 
      "msg", 
      "args", 
      "exc_info", 
      "extra"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pve_battle_hud.Logger.addHandler

- Kind: method
- Signature: (self, hdlr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hdlr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pve_battle_hud.Logger.callHandlers

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pve_battle_hud.Logger.critical

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### pve_battle_hud.Logger.debug

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1152, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### pve_battle_hud.Logger.error

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1190, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### pve_battle_hud.Logger.exception

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### pve_battle_hud.Logger.fatal

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### pve_battle_hud.Logger.findCaller

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pve_battle_hud.Logger.getChild

- Kind: method
- Signature: (self, suffix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "suffix"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pve_battle_hud.Logger.getEffectiveLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pve_battle_hud.Logger.handle

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "record"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pve_battle_hud.Logger.info

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### pve_battle_hud.Logger.isEnabledFor

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pve_battle_hud.Logger.log

- Kind: method
- Signature: (self, level, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "level", 
      "msg"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### pve_battle_hud.Logger.makeRecord

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "name", 
      "level", 
      "fn", 
      "lno", 
      "msg", 
      "args", 
      "exc_info", 
      "func", 
      "extra"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pve_battle_hud.Logger.removeHandler

- Kind: method
- Signature: (self, hdlr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hdlr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pve_battle_hud.Logger.setLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pve_battle_hud.Logger.warn

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1176, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### pve_battle_hud.Logger.warning

- Kind: method
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.Logger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/logging/__init__.py", 
    "first_line": 1176, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### pve_battle_hud.PVE_HUD_LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### pve_battle_hud.PrimaryObjectiveState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "APPEARANCE", 
    "COUNTDOWN", 
    "FAILURE", 
    "HIDDEN", 
    "INITIAL", 
    "LARGE_TIMER", 
    "LAST_REMIND", 
    "REGULAR", 
    "REMIND", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isCompleted"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### pve_battle_hud.PrimaryObjectiveState.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pve_battle_hud.PrimaryObjectiveState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pve_battle_hud.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pve_battle_hud.ProgressCounterState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "APPEARANCE", 
    "HIDDEN", 
    "INITIAL", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### pve_battle_hud.SecondaryObjectiveState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "APPEARANCE", 
    "COUNTDOWN", 
    "DISAPPEARANCE", 
    "FAILURE", 
    "HIDDEN", 
    "INITIAL", 
    "REGULAR", 
    "RESTORED", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### pve_battle_hud.WidgetType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALLY_LIST", 
    "BATTLE_COMMUNICATION", 
    "CHAT", 
    "COUNTDOWN", 
    "ENEMY_LIST", 
    "MINIMAP", 
    "PRIMARY_OBJECTIVE", 
    "PROGRESS_COUNTER", 
    "RESPAWN_HUD", 
    "SECONDARY_OBJECTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### pve_battle_hud.getPveHudLogger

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
    "filename": "scripts/common/pve_battle_hud.py", 
    "first_line": 11, 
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

- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger._log (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.addHandler (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.callHandlers (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.critical (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.debug (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.error (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.exception (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.fatal (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.findCaller (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.getChild (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.getEffectiveLevel (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.handle (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.info (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.isEnabledFor (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.log (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.makeRecord (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.removeHandler (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.setLevel (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.warn (Runtime class dictionary)
- pve_battle_hud.Logger — DECLARES_METHOD → pve_battle_hud.Logger.warning (Runtime class dictionary)
- pve_battle_hud.Logger — INHERITS → logging.Filterer (Runtime class __bases__)
- pve_battle_hud.PrimaryObjectiveState — DECLARES_METHOD → pve_battle_hud.PrimaryObjectiveState.isCompleted (Runtime class dictionary)
- pve_battle_hud.PrimaryObjectiveState — INHERITS → enum.IntEnum (Runtime class __bases__)
- pve_battle_hud.ProgressCounterState — INHERITS → enum.IntEnum (Runtime class __bases__)
- pve_battle_hud.SecondaryObjectiveState — INHERITS → enum.IntEnum (Runtime class __bases__)
- pve_battle_hud.WidgetType — INHERITS → enum.IntEnum (Runtime class __bases__)
- pve_battle_hud — IMPORTS → enum (Runtime module namespace reference)
- pve_battle_hud — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:30Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 28 relationships.
