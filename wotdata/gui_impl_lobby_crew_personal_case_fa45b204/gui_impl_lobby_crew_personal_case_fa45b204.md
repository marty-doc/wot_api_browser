# gui.impl.lobby.crew.personal_case runtime API

- Module: gui.impl.lobby.crew.personal_case
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:59Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.personal_case

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "IPersonalTab", 
    "personal_data_view"
  ]
}

### gui.impl.lobby.crew.personal_case.IPersonalTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onChangeTankman", 
    "onStopAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.personal_case.IPersonalTab.onChangeTankman

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.IPersonalTab", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/__init__.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.personal_case.IPersonalTab.onStopAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.personal_case.IPersonalTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/personal_case/__init__.py", 
    "first_line": 5, 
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

- gui.impl.lobby.crew.personal_case.IPersonalTab — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.IPersonalTab.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.IPersonalTab — DECLARES_METHOD → gui.impl.lobby.crew.personal_case.IPersonalTab.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.IPersonalTab — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case — IMPORTS → gui.impl.lobby.crew.personal_case.personal_data_view (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:59Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
