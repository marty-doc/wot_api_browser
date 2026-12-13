# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/tooltips/referral_program_builder.py
- Source type: loose
- Package: 
- SHA-1: 7e05986e010d1b7b0f5a8aa3cb6e5d5646223427
- Status: **SOURCE_PARSED**
- Module: referral_program_builder

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __all__ — assignment (line 7)
- getTooltipBuilders — function (line 9)

## Imports and inheritance

- referral_program_builder -> __future__ (IMPORTS, line 2)
- referral_program_builder -> gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS (IMPORTS, line 3)
- referral_program_builder -> gui.shared.tooltips (IMPORTS, line 4)
- referral_program_builder -> gui.shared.tooltips.builders (IMPORTS, line 5)
- referral_program_builder -> gui.shared.tooltips.referral_program.awards (IMPORTS, line 6)

## Function and method calls

- getTooltipBuilders -> DataBuilder (line 10)
- getTooltipBuilders -> AwardsTooltipData (line 10)
- getTooltipBuilders -> contexts.ToolTipContext (line 10)

## Attribute access

- TOOLTIPS_CONSTANTS.REFERRAL_AWARDS [LOAD] (line 10)
- TOOLTIPS_CONSTANTS.BLOCKS_DEFAULT_UI [LOAD] (line 10)
- contexts.ToolTipContext [LOAD] (line 10)

## Control flow and exception handling

- RETURN in getTooltipBuilders (line 10)

## Name references

- DataBuilder in getTooltipBuilders (line 10)
- TOOLTIPS_CONSTANTS in getTooltipBuilders (line 10)
- TOOLTIPS_CONSTANTS in getTooltipBuilders (line 10)
- AwardsTooltipData in getTooltipBuilders (line 10)
- contexts in getTooltipBuilders (line 10)
- None in getTooltipBuilders (line 10)
