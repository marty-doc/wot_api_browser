# Static script analysis

- Source: scripts/client/advent_calendar/messenger/__init__.pyc
- Source type: loose
- Package: 
- SHA-1: 239d559d39b1d5b6959d289f8895e14a3ec8c684
- Status: **BYTECODE_DECOMPILED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- registerAdventCalendarTokenQuestsSubFormatters — function (line 6)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> advent_calendar.messenger.formatters.token_quest_subformatters (IMPORTS, line 3)
- __init__ -> gui.shared.system_factory (IMPORTS, line 4)

## Function and method calls

- registerAdventCalendarTokenQuestsSubFormatters -> registerTokenQuestsSubFormatters (line 7)
- registerAdventCalendarTokenQuestsSubFormatters -> AdventCalendarQuestRewardFormatter (line 7)

## Attribute access


## Control flow and exception handling


## Name references

- registerTokenQuestsSubFormatters in registerAdventCalendarTokenQuestsSubFormatters (line 7)
- AdventCalendarQuestRewardFormatter in registerAdventCalendarTokenQuestsSubFormatters (line 7)
