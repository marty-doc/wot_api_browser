# grinch.gui.battle_results.composer runtime API

- Module: grinch.gui.battle_results.composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:09Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### grinch.gui.battle_results.composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BattleResult", 
    "GrinchBattleStatsComposer", 
    "RegularStatsComposer", 
    "absolute_import", 
    "namedtuple", 
    "showGrinchResultsView"
  ]
}

### grinch.gui.battle_results.composer.BattleResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleResult(results, reusable)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "results", 
    "reusable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### grinch.gui.battle_results.composer.BattleResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.BattleResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_results.composer.BattleResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.BattleResult", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_results.composer.BattleResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.BattleResult", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### grinch.gui.battle_results.composer.BattleResult.results

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_results.composer.BattleResult"
}

### grinch.gui.battle_results.composer.BattleResult.reusable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_results.composer.BattleResult"
}

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.composer.RegularStatsComposer"
  ]
}

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.GrinchBattleStatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_results/composer.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer.onResultsPosted

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.GrinchBattleStatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_results/composer.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.GrinchBattleStatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_results/composer.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.GrinchBattleStatsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "results", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_results/composer.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_results.composer.RegularStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onResultsPosted"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

### grinch.gui.battle_results.composer.RegularStatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.RegularStatsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/composer.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.battle_results.composer.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.battle_results.composer.showGrinchResultsView

- Kind: function
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/event_dispatcher.py", 
    "first_line": 40, 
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

- grinch.gui.battle_results.composer.BattleResult — DECLARES_METHOD → grinch.gui.battle_results.composer.BattleResult._asdict (Runtime class dictionary)
- grinch.gui.battle_results.composer.BattleResult — DECLARES_METHOD → grinch.gui.battle_results.composer.BattleResult._make (Runtime class dictionary)
- grinch.gui.battle_results.composer.BattleResult — DECLARES_METHOD → grinch.gui.battle_results.composer.BattleResult._replace (Runtime class dictionary)
- grinch.gui.battle_results.composer.BattleResult — DECLARES_PROPERTY → grinch.gui.battle_results.composer.BattleResult.results (Runtime property descriptor)
- grinch.gui.battle_results.composer.BattleResult — DECLARES_PROPERTY → grinch.gui.battle_results.composer.BattleResult.reusable (Runtime property descriptor)
- grinch.gui.battle_results.composer.BattleResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer — DECLARES_METHOD → grinch.gui.battle_results.composer.GrinchBattleStatsComposer.getVO (Runtime class dictionary)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer — DECLARES_METHOD → grinch.gui.battle_results.composer.GrinchBattleStatsComposer.onResultsPosted (Runtime class dictionary)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer — DECLARES_METHOD → grinch.gui.battle_results.composer.GrinchBattleStatsComposer.onShowResults (Runtime class dictionary)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer — DECLARES_METHOD → grinch.gui.battle_results.composer.GrinchBattleStatsComposer.setResults (Runtime class dictionary)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer — INHERITS → gui.battle_results.composer.RegularStatsComposer (Runtime class __bases__)
- grinch.gui.battle_results.composer.RegularStatsComposer — DECLARES_METHOD → grinch.gui.battle_results.composer.RegularStatsComposer.onResultsPosted (Runtime class dictionary)
- grinch.gui.battle_results.composer.RegularStatsComposer — INHERITS → gui.battle_results.composer.StatsComposer (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:09Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 13 relationships.
