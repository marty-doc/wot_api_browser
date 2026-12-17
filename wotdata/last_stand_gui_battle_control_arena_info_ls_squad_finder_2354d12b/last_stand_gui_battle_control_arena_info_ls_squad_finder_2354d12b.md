# last_stand.gui.battle_control.arena_info.ls_squad_finder runtime API

- Module: last_stand.gui.battle_control.arena_info.ls_squad_finder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:08Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.arena_info.ls_squad_finder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LSTeamScopeNumberingFinder", 
    "TeamScopeNumberingFinder", 
    "absolute_import", 
    "lrange"
  ]
}

### last_stand.gui.battle_control.arena_info.ls_squad_finder.LSTeamScopeNumberingFinder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getSquadRange"
  ], 
  "bases": [
    "gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder"
  ]
}

### last_stand.gui.battle_control.arena_info.ls_squad_finder.LSTeamScopeNumberingFinder._getSquadRange

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_squad_finder.LSTeamScopeNumberingFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/arena_info/ls_squad_finder.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_teamsSquadIndices", 
    "clear", 
    "findSquadSizes", 
    "findSquads", 
    "getNumberOfSquads"
  ], 
  "bases": [
    "gui.battle_control.arena_info.squad_finder._SquadFinder"
  ]
}

### last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.findSquadSizes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.findSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.getNumberOfSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/squad_finder.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_control.arena_info.ls_squad_finder.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.battle_control.arena_info.ls_squad_finder.LSTeamScopeNumberingFinder — DECLARES_METHOD → last_stand.gui.battle_control.arena_info.ls_squad_finder.LSTeamScopeNumberingFinder._getSquadRange (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_squad_finder.LSTeamScopeNumberingFinder — INHERITS → gui.battle_control.arena_info.squad_finder.TeamScopeNumberingFinder (Runtime class __bases__)
- last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder — DECLARES_METHOD → last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.clear (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder — DECLARES_METHOD → last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.findSquadSizes (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder — DECLARES_METHOD → last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.findSquads (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder — DECLARES_METHOD → last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder.getNumberOfSquads (Runtime class dictionary)
- last_stand.gui.battle_control.arena_info.ls_squad_finder.TeamScopeNumberingFinder — INHERITS → gui.battle_control.arena_info.squad_finder._SquadFinder (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:08Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 7 relationships.
