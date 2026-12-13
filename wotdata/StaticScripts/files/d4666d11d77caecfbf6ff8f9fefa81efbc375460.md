# Static script analysis

- Source: scripts/client/uilogging/prebattle_highlights/constants.py
- Source type: loose
- Package: 
- SHA-1: d3e031553ca6ff74c69d5318e09eb1c39f69498a
- Status: **SOURCE_PARSED**
- Module: constants

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FEATURE — assignment (line 4)
- PrebattleHighlightsLogAction — class (line 6)
  - Bases: Enum
- PrebattleHighlightsLogAction.VIEWED — assignment (line 7)
- PrebattleHighlightsLogAction.COLLAPSE — assignment (line 8)
- PrebattleHighlightsLogKeys — class (line 11)
  - Bases: Enum
- PrebattleHighlightsLogKeys.PBH — assignment (line 12)
- PrebattleHighlightsLogKeys.PBH_OUT_OF_FOCUS — assignment (line 13)
- PrebattleHighlightsLogKeys.FULLY_VIEWED — assignment (line 14)
- PrebattleHighlightsLogKeys.ESC — assignment (line 15)
- PrebattleHighlightsLogKeys.SETTINGS_PBH — assignment (line 16)
- PrebattleHighlightsLogKeys.SETTINGS_HISTORICAL — assignment (line 17)
- PrebattleHighlightsLogKeys.NOT_ENOUGH_TIME — assignment (line 18)

## Imports and inheritance

- constants -> __future__ (IMPORTS, line 2)
- constants -> enum (IMPORTS, line 3)
- constants.PrebattleHighlightsLogAction -> Enum (INHERITS, line 6)
- constants.PrebattleHighlightsLogKeys -> Enum (INHERITS, line 11)

## Function and method calls


## Attribute access


## Control flow and exception handling


## Name references

