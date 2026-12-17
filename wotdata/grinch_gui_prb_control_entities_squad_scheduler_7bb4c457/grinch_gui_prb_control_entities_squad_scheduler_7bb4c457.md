# grinch.gui.prb_control.entities.squad.scheduler runtime API

- Module: grinch.gui.prb_control.entities.squad.scheduler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:33Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### grinch.gui.prb_control.entities.squad.scheduler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GrinchScheduler", 
    "GrinchSquadScheduler", 
    "IGrinchController", 
    "absolute_import", 
    "dependency", 
    "nextTick"
  ]
}

### grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GrinchScheduler__grinchCtrl", 
    "_GrinchScheduler__update", 
    "_doLeave", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.scheduler.BaseScheduler"
  ]
}

### grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler._GrinchScheduler__update

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/prb_control/entities/pre_queue/scheduler.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.GrinchSquadScheduler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_GrinchSquadScheduler__grinchCtrl", 
    "_doLeave"
  ], 
  "bases": [
    "grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler"
  ]
}

### grinch.gui.prb_control.entities.squad.scheduler.GrinchSquadScheduler._doLeave

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.GrinchSquadScheduler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/prb_control/entities/squad/scheduler.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController"
}

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.prb_control.entities.squad.scheduler.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.prb_control.entities.squad.scheduler.nextTick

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

- grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler._GrinchScheduler__update (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler._doLeave (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler.fini (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler.init (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.GrinchScheduler — INHERITS → gui.prb_control.entities.base.scheduler.BaseScheduler (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.scheduler.GrinchSquadScheduler — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.GrinchSquadScheduler._doLeave (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.GrinchSquadScheduler — INHERITS → grinch.gui.prb_control.entities.pre_queue.scheduler.GrinchScheduler (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController — DECLARES_METHOD → grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController — DECLARES_PROPERTY → grinch.gui.prb_control.entities.squad.scheduler.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.prb_control.entities.squad.scheduler.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.prb_control.entities.squad.scheduler — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:33Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
