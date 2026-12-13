# Static script analysis

- Source: scripts/client/advent_calendar/gui/shared/events.pyc
- Source type: loose
- Package: 
- SHA-1: 27bf3a9346a2af455edd4fd6817b781c0a4e6f2e
- Status: **BYTECODE_DECOMPILED**
- Module: events

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- AdventCalendarEvent — class (line 5)
  - Bases: HasCtxEvent
- AdventCalendarEvent.PROGRESSION_REWARD_VIEWED — assignment (line 6)
- AdventCalendarEvent.CHANGE_BLUR_STATUS — assignment (line 7)
- AdventCalendarEvent.INTRO_CLOSE_STARTED — assignment (line 8)

## Imports and inheritance

- events -> __future__ (IMPORTS, line 2)
- events -> gui.shared.events (IMPORTS, line 3)
- events.AdventCalendarEvent -> HasCtxEvent (INHERITS, line 5)

## Function and method calls


## Attribute access


## Control flow and exception handling


## Name references

