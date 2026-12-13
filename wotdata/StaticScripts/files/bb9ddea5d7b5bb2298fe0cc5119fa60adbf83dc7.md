# Static script analysis

- Source: scripts/client/frontline/gui/Scaleform/daapi/view/tooltips/frontline_battle_builders.pyc
- Source type: loose
- Package: 
- SHA-1: 5aa4ee1a9e1688db3d3df5bcf43a1df566dba5c4
- Status: **BYTECODE_DECOMPILED**
- Module: frontline_battle_builders

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __all__ — assignment (line 8)
- getTooltipBuilders — function (line 10)

## Imports and inheritance

- frontline_battle_builders -> __future__ (IMPORTS, line 2)
- frontline_battle_builders -> gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS (IMPORTS, line 3)
- frontline_battle_builders -> gui.shared.tooltips.builders (IMPORTS, line 4)
- frontline_battle_builders -> frontline.gui.shared.tooltips.FLRandomReserve (IMPORTS, line 5)
- frontline_battle_builders -> frontline.gui.Scaleform.daapi.view.battle.tooltips.epic_battle_tooltips (IMPORTS, line 6)
- frontline_battle_builders -> gui.shared.tooltips (IMPORTS, line 7)

## Function and method calls

- getTooltipBuilders -> DataBuilder (line 11)
- getTooltipBuilders -> FLRandomReserve (line 11)
- getTooltipBuilders -> _FLRandomReserveContext (line 11)
- getTooltipBuilders -> DataBuilder (line 11)
- getTooltipBuilders -> EpicRankUnlockTooltipData (line 11)
- getTooltipBuilders -> contexts.ToolTipContext (line 11)

## Attribute access

- TOOLTIPS_CONSTANTS.FRONTLINE_RANDOM_RESERVE [LOAD] (line 11)
- TOOLTIPS_CONSTANTS.BLOCKS_DEFAULT_UI [LOAD] (line 11)
- TOOLTIPS_CONSTANTS.EPIC_RANK_UNLOCK_INFO [LOAD] (line 11)
- TOOLTIPS_CONSTANTS.BLOCKS_DEFAULT_UI [LOAD] (line 11)
- contexts.ToolTipContext [LOAD] (line 11)

## Control flow and exception handling

- RETURN in getTooltipBuilders (line 11)

## Name references

- DataBuilder in getTooltipBuilders (line 11)
- TOOLTIPS_CONSTANTS in getTooltipBuilders (line 11)
- TOOLTIPS_CONSTANTS in getTooltipBuilders (line 11)
- FLRandomReserve in getTooltipBuilders (line 11)
- _FLRandomReserveContext in getTooltipBuilders (line 11)
- DataBuilder in getTooltipBuilders (line 11)
- TOOLTIPS_CONSTANTS in getTooltipBuilders (line 11)
- TOOLTIPS_CONSTANTS in getTooltipBuilders (line 11)
- EpicRankUnlockTooltipData in getTooltipBuilders (line 11)
- contexts in getTooltipBuilders (line 11)
- None in getTooltipBuilders (line 11)
