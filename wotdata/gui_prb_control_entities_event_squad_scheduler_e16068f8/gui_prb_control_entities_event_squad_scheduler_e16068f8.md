# gui.prb_control.entities.event.squad.scheduler runtime API

- Module: gui.prb_control.entities.event.squad.scheduler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:21Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.event.squad.scheduler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EventScheduler", 
    "EventSquadScheduler", 
    "PREBATTLE_ACTION_NAME", 
    "PrbAction", 
    "adisp_process", 
    "prbDispatcherProperty"
  ]
}

### gui.prb_control.entities.event.squad.scheduler.EventScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EventScheduler__eventBattlesCtrl", 
    "_EventScheduler__show", 
    "_EventScheduler__update", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### gui.prb_control.entities.event.squad.scheduler.EventScheduler._EventScheduler__show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventScheduler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "status", 
      "isInit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/event/pre_queue/scheduler.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.event.squad.scheduler.EventScheduler._EventScheduler__update

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/pre_queue/scheduler.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.event.squad.scheduler.EventScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/pre_queue/scheduler.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.event.squad.scheduler.EventScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/pre_queue/scheduler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_doLeave", 
    "_doSelect", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler"
  ]
}

### gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/event/squad/scheduler.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler._doSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler"
}

### gui.prb_control.entities.event.squad.scheduler.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.event.squad.scheduler.PrbAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.event.squad.scheduler.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.event.squad.scheduler.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.event.squad.scheduler.EventScheduler — DECLARES_METHOD → gui.prb_control.entities.event.squad.scheduler.EventScheduler._EventScheduler__show (Runtime class dictionary)
- gui.prb_control.entities.event.squad.scheduler.EventScheduler — DECLARES_METHOD → gui.prb_control.entities.event.squad.scheduler.EventScheduler._EventScheduler__update (Runtime class dictionary)
- gui.prb_control.entities.event.squad.scheduler.EventScheduler — DECLARES_METHOD → gui.prb_control.entities.event.squad.scheduler.EventScheduler.fini (Runtime class dictionary)
- gui.prb_control.entities.event.squad.scheduler.EventScheduler — DECLARES_METHOD → gui.prb_control.entities.event.squad.scheduler.EventScheduler.init (Runtime class dictionary)
- gui.prb_control.entities.event.squad.scheduler.EventScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler — DECLARES_METHOD → gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler._doLeave (Runtime class dictionary)
- gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler — DECLARES_METHOD → gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler._doSelect (Runtime class dictionary)
- gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler — DECLARES_PROPERTY → gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.event.squad.scheduler.EventSquadScheduler — INHERITS → gui.prb_control.entities.event.pre_queue.scheduler.EventScheduler (Runtime class __bases__)
- gui.prb_control.entities.event.squad.scheduler.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.event.squad.scheduler.PrbAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.event.squad.scheduler.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:21Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 12 relationships.
