# fun_random.gui.sounds.ambients runtime API

- Module: fun_random.gui.sounds.ambients
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:20Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### fun_random.gui.sounds.ambients

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BattleResultsEnv", 
    "FunRandomBattleResultsEnv", 
    "absolute_import"
  ]
}

### fun_random.gui.sounds.ambients.BattleResultsEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### fun_random.gui.sounds.ambients.BattleResultsEnv._clearMusicEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.sounds.ambients.BattleResultsEnv._getLastWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.sounds.ambients.BattleResultsEnv._onMusicFinished

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCompleted"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.sounds.ambients.BattleResultsEnv.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.sounds.ambients.BattleResultsEnv.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getLastWinStatus"
  ], 
  "bases": [
    "gui.sounds.ambients.BattleResultsEnv"
  ]
}

### fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv._getLastWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/sounds/ambients.py", 
    "first_line": 8, 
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

- fun_random.gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → fun_random.gui.sounds.ambients.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → fun_random.gui.sounds.ambients.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → fun_random.gui.sounds.ambients.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → fun_random.gui.sounds.ambients.BattleResultsEnv.start (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → fun_random.gui.sounds.ambients.BattleResultsEnv.stop (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv — DECLARES_METHOD → fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv — INHERITS → gui.sounds.ambients.BattleResultsEnv (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:20Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
