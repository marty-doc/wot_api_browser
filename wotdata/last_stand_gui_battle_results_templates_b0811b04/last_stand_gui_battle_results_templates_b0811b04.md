# last_stand.gui.battle_results.templates runtime API

- Module: last_stand.gui.battle_results.templates
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:25Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_results.templates

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "GainCreditsValueInBattleItem", 
    "LS_BATTLE_COMMON_STATS_BLOCK", 
    "LS_PERSONAL_REWARDS_BLOCK", 
    "LS_PERSONAL_REWARDS_VO_META", 
    "LS_TEAM_ITEM_VO_META", 
    "LS_TOTAL_RESULTS_BLOCK", 
    "LS_TOTAL_VO_META", 
    "QuestsProgressBlock", 
    "_RECORD", 
    "absolute_import", 
    "base", 
    "ex", 
    "regular"
  ]
}

### last_stand.gui.battle_results.templates.GainCreditsValueInBattleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.details._GainResourceInBattleItem"
  ]
}

### last_stand.gui.battle_results.templates.QuestsProgressBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_QuestsProgressBlock__eventsCache", 
    "_QuestsProgressBlock__sortCommonQuestsFunc", 
    "_QuestsProgressBlock__sortPersonalMissions", 
    "getVO", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### last_stand.gui.battle_results.templates.QuestsProgressBlock._QuestsProgressBlock__sortCommonQuestsFunc

- Kind: method
- Signature: (aData, bData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.templates.QuestsProgressBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "aData", 
      "bData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.templates.QuestsProgressBlock._QuestsProgressBlock__sortPersonalMissions

- Kind: method
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.templates.QuestsProgressBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.templates.QuestsProgressBlock.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.templates.QuestsProgressBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.templates.QuestsProgressBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.templates.QuestsProgressBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.templates._RECORD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.battle_results.templates.GainCreditsValueInBattleItem — INHERITS → gui.battle_results.components.details._GainResourceInBattleItem (Runtime class __bases__)
- last_stand.gui.battle_results.templates.QuestsProgressBlock — DECLARES_METHOD → last_stand.gui.battle_results.templates.QuestsProgressBlock._QuestsProgressBlock__sortCommonQuestsFunc (Runtime class dictionary)
- last_stand.gui.battle_results.templates.QuestsProgressBlock — DECLARES_METHOD → last_stand.gui.battle_results.templates.QuestsProgressBlock._QuestsProgressBlock__sortPersonalMissions (Runtime class dictionary)
- last_stand.gui.battle_results.templates.QuestsProgressBlock — DECLARES_METHOD → last_stand.gui.battle_results.templates.QuestsProgressBlock.getVO (Runtime class dictionary)
- last_stand.gui.battle_results.templates.QuestsProgressBlock — DECLARES_METHOD → last_stand.gui.battle_results.templates.QuestsProgressBlock.setRecord (Runtime class dictionary)
- last_stand.gui.battle_results.templates.QuestsProgressBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- last_stand.gui.battle_results.templates._RECORD — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_results.templates — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- last_stand.gui.battle_results.templates — IMPORTS → gui.battle_results.templates.regular (Runtime module namespace reference)
- last_stand.gui.battle_results.templates — IMPORTS → last_stand.gui.battle_results.components (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:25Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 10 relationships.
