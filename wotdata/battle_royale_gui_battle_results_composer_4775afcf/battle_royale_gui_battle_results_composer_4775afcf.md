# battle_royale.gui.battle_results.composer runtime API

- Module: battle_royale.gui.battle_results.composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:07Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_results.composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BattleRoyaleStatsComposer", 
    "IBattleResultStatsCtrl", 
    "absolute_import", 
    "base", 
    "event_dispatcher", 
    "templates"
  ]
}

### battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

### battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/composer.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/composer.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/composer.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/composer.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "results", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/composer.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CTRL_IMPL_TYPE_FLASH", 
    "CTRL_IMPL_TYPE_GAMEFACE", 
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "results", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/stats_ctrl.py", 
    "first_line": 27, 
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

- battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer — DECLARES_METHOD → battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.clear (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer — DECLARES_METHOD → battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.getVO (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer — DECLARES_METHOD → battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.onResultsPosted (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer — DECLARES_METHOD → battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.onShowResults (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer — DECLARES_METHOD → battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.setResults (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer — INHERITS → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_PROPERTY → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.composer — IMPORTS → battle_royale.gui.battle_results.templates (Runtime module namespace reference)
- battle_royale.gui.battle_results.composer — IMPORTS → battle_royale.gui.shared.event_dispatcher (Runtime module namespace reference)
- battle_royale.gui.battle_results.composer — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:07Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 18 relationships.
