# comp7_core.gui.battle_results.components.progress runtime API

- Module: comp7_core.gui.battle_results.components.progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:29Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### comp7_core.gui.battle_results.components.progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BattlePassProgressBlock", 
    "Comp7CoreBattlePassProgressBlock", 
    "R", 
    "_POST_BATTLE_RES", 
    "absolute_import", 
    "backport"
  ]
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattlePassProgressBlock__battlePass", 
    "_BattlePassProgressBlock__formatBattlePassPoints", 
    "_BattlePassProgressBlock__formatBattlePassProgress", 
    "_BattlePassProgressBlock__getChapterName", 
    "_BattlePassProgressBlock__getMissionState", 
    "_BattlePassProgressBlock__getPointsInfo", 
    "_BattlePassProgressBlock__getProgressBarType", 
    "_BattlePassProgressBlock__makePointsInfo", 
    "_BattlePassProgressBlock__makePointsList", 
    "_BattlePassProgressBlock__makeProgressAwards", 
    "_BattlePassProgressBlock__makeProgressList", 
    "_BattlePassProgressBlock__makeProgressQuestInfo", 
    "_getDescription", 
    "_getProgressDiffTooltip", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassPoints

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassProgress

- Kind: method
- Signature: (cls, progress, level, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "progress", 
      "level", 
      "chapter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getChapterName

- Kind: method
- Signature: (cls, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "chapterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getMissionState

- Kind: method
- Signature: (isDone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isDone"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getPointsInfo

- Kind: method
- Signature: (description, tooltip, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "description", 
      "tooltip", 
      "points"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getProgressBarType

- Kind: method
- Signature: (needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "needShow"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsInfo

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsList

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressAwards

- Kind: method
- Signature: (progress, chapter, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "progress", 
      "chapter", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressList

- Kind: method
- Signature: (cls, progress, chapter, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "progress", 
      "chapter", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressQuestInfo

- Kind: method
- Signature: (cls, progress, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "progress", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._getDescription

- Kind: method
- Signature: (progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._getProgressDiffTooltip

- Kind: method
- Signature: (progress, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "progress", 
      "chapterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/progress.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock", 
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
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getDescription", 
    "_getProgressDiffTooltip"
  ], 
  "bases": [
    "gui.battle_results.components.progress.BattlePassProgressBlock"
  ]
}

### comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock._getDescription

- Kind: method
- Signature: (progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_results/components/progress.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock._getProgressDiffTooltip

- Kind: method
- Signature: (progress, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "progress", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_results/components/progress.py", 
    "first_line": 20, 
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

- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassPoints (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassProgress (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getChapterName (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getMissionState (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getPointsInfo (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getProgressBarType (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsInfo (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsList (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressAwards (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressList (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressQuestInfo (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._getDescription (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._getProgressDiffTooltip (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock._getDescription (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock._getProgressDiffTooltip (Runtime class dictionary)
- comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock — INHERITS → gui.battle_results.components.progress.BattlePassProgressBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.progress — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:29Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
