# festivity.dummy.df_controller runtime API

- Module: festivity.dummy.df_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:43Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### festivity.dummy.df_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DummyController", 
    "Event", 
    "IFestivityController", 
    "absolute_import"
  ]
}

### festivity.dummy.df_controller.DummyController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### festivity.dummy.df_controller.DummyController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.dummy.df_controller.DummyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/festivity/dummy/df_controller.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.dummy.df_controller.IFestivityController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "isEnabled", 
    "onStateChanged", 
    "serverSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### festivity.dummy.df_controller.IFestivityController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.dummy.df_controller.IFestivityController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2414, 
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

- festivity.dummy.df_controller.DummyController — DECLARES_METHOD → festivity.dummy.df_controller.DummyController.isEnabled (Runtime class dictionary)
- festivity.dummy.df_controller.DummyController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- festivity.dummy.df_controller.IFestivityController — DECLARES_METHOD → festivity.dummy.df_controller.IFestivityController.isEnabled (Runtime class dictionary)
- festivity.dummy.df_controller.IFestivityController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- festivity.dummy.df_controller — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:43Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
