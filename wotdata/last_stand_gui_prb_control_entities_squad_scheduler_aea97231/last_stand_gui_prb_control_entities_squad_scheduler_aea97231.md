# last_stand.gui.prb_control.entities.squad.scheduler runtime API

- Module: last_stand.gui.prb_control.entities.squad.scheduler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:32Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### last_stand.gui.prb_control.entities.squad.scheduler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LastStandBattleScheduler", 
    "LastStandSquadScheduler", 
    "absolute_import", 
    "nextTick"
  ]
}

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LastStandBattleScheduler__onEventDisabled", 
    "_LastStandBattleScheduler__onSettingsUpdate", 
    "_doLeave", 
    "_showRandomHangar", 
    "fini", 
    "init", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._LastStandBattleScheduler__onEventDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._LastStandBattleScheduler__onSettingsUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._showRandomHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandSquadScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_doLeave"
  ], 
  "bases": [
    "last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler"
  ]
}

### last_stand.gui.prb_control.entities.squad.scheduler.LastStandSquadScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.squad.scheduler.LastStandSquadScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/squad/scheduler.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.entities.squad.scheduler.nextTick

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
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

- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._LastStandBattleScheduler__onEventDisabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._LastStandBattleScheduler__onSettingsUpdate (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._doLeave (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler._showRandomHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandBattleScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandSquadScheduler — DECLARES_METHOD → last_stand.gui.prb_control.entities.squad.scheduler.LastStandSquadScheduler._doLeave (Runtime class dictionary)
- last_stand.gui.prb_control.entities.squad.scheduler.LastStandSquadScheduler — INHERITS → last_stand.gui.prb_control.entities.pre_queue.scheduler.LastStandBattleScheduler (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:32Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 9 relationships.
