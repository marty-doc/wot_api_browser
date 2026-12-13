# Static script analysis

- Source: scripts/client/AdventCalendarPersonality.pyc
- Source type: loose
- Package: 
- SHA-1: 680465b0385e4ae249ec62dd71a7e3e741275e30
- Status: **BYTECODE_DECOMPILED**
- Module: AdventCalendarPersonality

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- preInit — function (line 8)
- init — function (line 15)
- start — function (line 19)
- fini — function (line 23)

## Imports and inheritance

- AdventCalendarPersonality -> __future__ (IMPORTS, line 2)
- AdventCalendarPersonality -> advent_calendar.gui.Scaleform (IMPORTS, line 3)
- AdventCalendarPersonality -> advent_calendar.messenger (IMPORTS, line 4)
- AdventCalendarPersonality -> advent_calendar.notification (IMPORTS, line 5)
- AdventCalendarPersonality -> advent_calendar.skeletons (IMPORTS, line 6)

## Function and method calls

- preInit -> registerAdventCalendarController (line 9)
- preInit -> registerAdventCalendarScaleform (line 10)
- preInit -> registerAdventCalendarTokenQuestsSubFormatters (line 11)
- preInit -> registerAdventNotifications (line 12)

## Attribute access


## Control flow and exception handling


## Name references

- registerAdventCalendarController in preInit (line 9)
- registerAdventCalendarScaleform in preInit (line 10)
- registerAdventCalendarTokenQuestsSubFormatters in preInit (line 11)
- registerAdventNotifications in preInit (line 12)
