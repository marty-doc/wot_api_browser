# Static script analysis

- Source: scripts/client/advent_calendar/gui/Scaleform/daapi/view/tooltips/feature_tooltips.py
- Source type: loose
- Package: 
- SHA-1: 684291cb6ae65c2f72b86eca1a19620dca460f2f
- Status: **SOURCE_PARSED**
- Module: feature_tooltips

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- AdventCalendarNotRecruitedTooltipData — class (line 7)
  - Bases: NotRecruitedTooltipData
- AdventCalendarNotRecruitedTooltipData._packBlocks — method (line 9)
  - Arguments: self
- AdventCalendarNotRecruitedTooltipData._packBlocks.items — assignment (line 11)
- AdventCalendarCustomizationTooltipData — class (line 16)
  - Bases: ElementAwardTooltip
- AdventCalendarCustomizationTooltipData._packBlocks — method (line 18)
  - Arguments: self; questID
- AdventCalendarCustomizationTooltipData._packBlocks.items — assignment (line 19)

## Imports and inheritance

- feature_tooltips -> __future__ (IMPORTS, line 2)
- feature_tooltips -> advent_calendar.gui.Scaleform.daapi.view.tooltips.common_blocks (IMPORTS, line 3)
- feature_tooltips -> gui.Scaleform.daapi.view.lobby.customization.tooltips (IMPORTS, line 4)
- feature_tooltips -> gui.shared.tooltips.tankman (IMPORTS, line 5)
- feature_tooltips.AdventCalendarNotRecruitedTooltipData -> NotRecruitedTooltipData (INHERITS, line 7)
- feature_tooltips.AdventCalendarCustomizationTooltipData -> ElementAwardTooltip (INHERITS, line 16)

## Function and method calls

- AdventCalendarNotRecruitedTooltipData._packBlocks -> super()._packBlocks (line 11)
- AdventCalendarNotRecruitedTooltipData._packBlocks -> super (line 11)
- AdventCalendarNotRecruitedTooltipData._packBlocks -> items.append (line 12)
- AdventCalendarNotRecruitedTooltipData._packBlocks -> AdventCalendarProgressionRewardTooltipData.packProgressionBlock (line 12)
- AdventCalendarCustomizationTooltipData._packBlocks -> super()._packBlocks (line 19)
- AdventCalendarCustomizationTooltipData._packBlocks -> super (line 19)
- AdventCalendarCustomizationTooltipData._packBlocks -> items.append (line 20)
- AdventCalendarCustomizationTooltipData._packBlocks -> AdventCalendarProgressionRewardTooltipData.packProgressionBlock (line 20)

## Attribute access

- super()._packBlocks [LOAD] (line 11)
- items.append [LOAD] (line 12)
- AdventCalendarProgressionRewardTooltipData.packProgressionBlock [LOAD] (line 12)
- super()._packBlocks [LOAD] (line 19)
- items.append [LOAD] (line 20)
- AdventCalendarProgressionRewardTooltipData.packProgressionBlock [LOAD] (line 20)

## Control flow and exception handling

- RETURN in AdventCalendarNotRecruitedTooltipData._packBlocks (line 13)
- RETURN in AdventCalendarCustomizationTooltipData._packBlocks (line 21)

## Name references

- args in AdventCalendarNotRecruitedTooltipData._packBlocks (line 10)
- super in AdventCalendarNotRecruitedTooltipData._packBlocks (line 11)
- AdventCalendarNotRecruitedTooltipData in AdventCalendarNotRecruitedTooltipData._packBlocks (line 11)
- self in AdventCalendarNotRecruitedTooltipData._packBlocks (line 11)
- invID in AdventCalendarNotRecruitedTooltipData._packBlocks (line 11)
- items in AdventCalendarNotRecruitedTooltipData._packBlocks (line 12)
- AdventCalendarProgressionRewardTooltipData in AdventCalendarNotRecruitedTooltipData._packBlocks (line 12)
- questID in AdventCalendarNotRecruitedTooltipData._packBlocks (line 12)
- items in AdventCalendarNotRecruitedTooltipData._packBlocks (line 13)
- super in AdventCalendarCustomizationTooltipData._packBlocks (line 19)
- AdventCalendarCustomizationTooltipData in AdventCalendarCustomizationTooltipData._packBlocks (line 19)
- self in AdventCalendarCustomizationTooltipData._packBlocks (line 19)
- args in AdventCalendarCustomizationTooltipData._packBlocks (line 19)
- items in AdventCalendarCustomizationTooltipData._packBlocks (line 20)
- AdventCalendarProgressionRewardTooltipData in AdventCalendarCustomizationTooltipData._packBlocks (line 20)
- questID in AdventCalendarCustomizationTooltipData._packBlocks (line 20)
- items in AdventCalendarCustomizationTooltipData._packBlocks (line 21)
