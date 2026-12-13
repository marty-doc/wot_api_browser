# comp7_core.gui.battle_results.components.progress runtime API

- Module: comp7_core.gui.battle_results.components.progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:16Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### comp7_core.gui.battle_results.components.progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 19, 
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
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassProgress

- Kind: method
- Signature: (cls, progress, level, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getChapterName

- Kind: method
- Signature: (cls, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getMissionState

- Kind: method
- Signature: (isDone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getPointsInfo

- Kind: method
- Signature: (description, tooltip, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getProgressBarType

- Kind: method
- Signature: (needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsInfo

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsList

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressAwards

- Kind: method
- Signature: (progress, chapter, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressList

- Kind: method
- Signature: (cls, progress, chapter, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressQuestInfo

- Kind: method
- Signature: (cls, progress, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._getDescription

- Kind: method
- Signature: (progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock._getProgressDiffTooltip

- Kind: method
- Signature: (progress, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.BattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock"
}

### comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock._getProgressDiffTooltip

- Kind: method
- Signature: (progress, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.progress.Comp7CoreBattlePassProgressBlock"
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

- 2026-12-12T22:39:22Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
