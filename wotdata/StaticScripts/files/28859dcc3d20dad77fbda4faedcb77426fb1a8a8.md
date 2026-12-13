# Static script analysis

- Source: scripts/client/advent_calendar/gui/feature/processor.pyc
- Source type: loose
- Package: 
- SHA-1: 099933e110cd07f6fad71f6792973cf1d06e892e
- Status: **BYTECODE_DECOMPILED**
- Module: processor

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _logger — assignment (line 6)
- AdventCalendarDoorsProcessor — class (line 8)
  - Bases: Processor
- AdventCalendarDoorsProcessor.__init__ — method (line 10)
  - Arguments: self; dayID; currency
  - Defaults: Str(s='')
- AdventCalendarDoorsProcessor._errorHandler — method (line 15)
  - Arguments: self; code; errStr; ctx
  - Defaults: Str(s=''); Name(id='None', ctx=Load())
- AdventCalendarDoorsProcessor._request — method (line 19)
  - Arguments: self; callback

## Imports and inheritance

- processor -> __future__ (IMPORTS, line 2)
- processor -> BigWorld (IMPORTS, line 3)
- processor -> logging (IMPORTS, line 4)
- processor -> gui.shared.gui_items.processors (IMPORTS, line 5)
- processor.AdventCalendarDoorsProcessor -> Processor (INHERITS, line 8)

## Function and method calls

- processor -> logging.getLogger (line 6)
- AdventCalendarDoorsProcessor.__init__ -> super().__init__ (line 11)
- AdventCalendarDoorsProcessor.__init__ -> super (line 11)
- AdventCalendarDoorsProcessor._errorHandler -> _logger.error (line 16)
- AdventCalendarDoorsProcessor._errorHandler -> super()._errorHandler (line 17)
- AdventCalendarDoorsProcessor._errorHandler -> super (line 17)
- AdventCalendarDoorsProcessor._request -> _logger.debug (line 20)
- AdventCalendarDoorsProcessor._request -> BigWorld.player().AdventCalendarAccountComponent.openAdventCalendarDoor (line 21)
- AdventCalendarDoorsProcessor._request -> BigWorld.player (line 21)
- AdventCalendarDoorsProcessor._request -> self._response (line 21)

## Attribute access

- logging.getLogger [LOAD] (line 6)
- super().__init__ [LOAD] (line 11)
- self.__dayID [STORE] (line 12)
- self.__currency [STORE] (line 13)
- _logger.error [LOAD] (line 16)
- self.__dayID [LOAD] (line 16)
- super()._errorHandler [LOAD] (line 17)
- _logger.debug [LOAD] (line 20)
- self.__dayID [LOAD] (line 20)
- BigWorld.player().AdventCalendarAccountComponent.openAdventCalendarDoor [LOAD] (line 21)
- BigWorld.player().AdventCalendarAccountComponent [LOAD] (line 21)
- BigWorld.player [LOAD] (line 21)
- self.__dayID [LOAD] (line 21)
- self.__currency [LOAD] (line 21)
- self._response [LOAD] (line 21)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in AdventCalendarDoorsProcessor.__init__ (line 12)
- ATTRIBUTE_ASSIGNMENT in AdventCalendarDoorsProcessor.__init__ (line 13)
- RETURN in AdventCalendarDoorsProcessor._errorHandler (line 17)

## Name references

- logging in processor (line 6)
- __name__ in processor (line 6)
- super in AdventCalendarDoorsProcessor.__init__ (line 11)
- AdventCalendarDoorsProcessor in AdventCalendarDoorsProcessor.__init__ (line 11)
- self in AdventCalendarDoorsProcessor.__init__ (line 11)
- self in AdventCalendarDoorsProcessor.__init__ (line 12)
- dayID in AdventCalendarDoorsProcessor.__init__ (line 12)
- self in AdventCalendarDoorsProcessor.__init__ (line 13)
- currency in AdventCalendarDoorsProcessor.__init__ (line 13)
- _logger in AdventCalendarDoorsProcessor._errorHandler (line 16)
- self in AdventCalendarDoorsProcessor._errorHandler (line 16)
- code in AdventCalendarDoorsProcessor._errorHandler (line 16)
- errStr in AdventCalendarDoorsProcessor._errorHandler (line 16)
- super in AdventCalendarDoorsProcessor._errorHandler (line 17)
- AdventCalendarDoorsProcessor in AdventCalendarDoorsProcessor._errorHandler (line 17)
- self in AdventCalendarDoorsProcessor._errorHandler (line 17)
- code in AdventCalendarDoorsProcessor._errorHandler (line 17)
- errStr in AdventCalendarDoorsProcessor._errorHandler (line 17)
- ctx in AdventCalendarDoorsProcessor._errorHandler (line 17)
- _logger in AdventCalendarDoorsProcessor._request (line 20)
- self in AdventCalendarDoorsProcessor._request (line 20)
- BigWorld in AdventCalendarDoorsProcessor._request (line 21)
- self in AdventCalendarDoorsProcessor._request (line 21)
- self in AdventCalendarDoorsProcessor._request (line 21)
- self in AdventCalendarDoorsProcessor._request (line 21)
- code in AdventCalendarDoorsProcessor._request (line 21)
- callback in AdventCalendarDoorsProcessor._request (line 21)
- errStr in AdventCalendarDoorsProcessor._request (line 21)
