# Static script analysis

- Source: scripts/client/helpers/events_handler.pyc
- Source type: loose
- Package: 
- SHA-1: 479669adcf7f3b57fe3fd35250975433f780b3fe
- Status: **BYTECODE_DECOMPILED**
- Module: events_handler

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- EventsHandler — class (line 10)
  - Bases: object
- EventsHandler.__slots__ — assignment (line 11)
- EventsHandler._getCallbacks — method (line 13)
  - Arguments: self
- EventsHandler._getListeners — method (line 16)
  - Arguments: self
- EventsHandler._getEvents — method (line 19)
  - Arguments: self
- EventsHandler._getRestrictions — method (line 22)
  - Arguments: self
- EventsHandler._subscribe — method (line 25)
  - Arguments: self
- EventsHandler._unsubscribe — method (line 36)
  - Arguments: self

## Imports and inheritance

- events_handler -> __future__ (IMPORTS, line 2)
- events_handler -> typing (IMPORTS, line 3)
- events_handler -> gui.ClientUpdateManager (IMPORTS, line 4)
- events_handler -> gui.shared (IMPORTS, line 5)
- events_handler -> typing (IMPORTS, line 7)
- events_handler -> Event (IMPORTS, line 8)
- events_handler.EventsHandler -> object (INHERITS, line 10)

## Function and method calls

- EventsHandler._getCallbacks -> tuple (line 14)
- EventsHandler._getListeners -> tuple (line 17)
- EventsHandler._getEvents -> tuple (line 20)
- EventsHandler._getRestrictions -> tuple (line 23)
- EventsHandler._subscribe -> g_clientUpdateManager.addCallbacks (line 26)
- EventsHandler._subscribe -> dict (line 26)
- EventsHandler._subscribe -> self._getCallbacks (line 26)
- EventsHandler._subscribe -> self._getListeners (line 27)
- EventsHandler._subscribe -> g_eventBus.addListener (line 28)
- EventsHandler._subscribe -> self._getRestrictions (line 30)
- EventsHandler._subscribe -> g_eventBus.addRestriction (line 31)
- EventsHandler._subscribe -> self._getEvents (line 33)
- EventsHandler._unsubscribe -> self._getEvents (line 37)
- EventsHandler._unsubscribe -> self._getRestrictions (line 40)
- EventsHandler._unsubscribe -> g_eventBus.removeRestriction (line 41)
- EventsHandler._unsubscribe -> self._getListeners (line 43)
- EventsHandler._unsubscribe -> g_eventBus.removeListener (line 44)
- EventsHandler._unsubscribe -> g_clientUpdateManager.removeObjectCallbacks (line 46)

## Attribute access

- g_clientUpdateManager.addCallbacks [LOAD] (line 26)
- self._getCallbacks [LOAD] (line 26)
- self._getListeners [LOAD] (line 27)
- g_eventBus.addListener [LOAD] (line 28)
- self._getRestrictions [LOAD] (line 30)
- g_eventBus.addRestriction [LOAD] (line 31)
- self._getEvents [LOAD] (line 33)
- self._getEvents [LOAD] (line 37)
- self._getRestrictions [LOAD] (line 40)
- g_eventBus.removeRestriction [LOAD] (line 41)
- self._getListeners [LOAD] (line 43)
- g_eventBus.removeListener [LOAD] (line 44)
- g_clientUpdateManager.removeObjectCallbacks [LOAD] (line 46)

## Control flow and exception handling

- IF in events_handler (line 6)
- RETURN in EventsHandler._getCallbacks (line 14)
- RETURN in EventsHandler._getListeners (line 17)
- RETURN in EventsHandler._getEvents (line 20)
- RETURN in EventsHandler._getRestrictions (line 23)
- FOR in EventsHandler._subscribe (line 27)
- FOR in EventsHandler._subscribe (line 30)
- FOR in EventsHandler._subscribe (line 33)
- AUGMENTED_ASSIGNMENT in EventsHandler._subscribe (line 34)
- FOR in EventsHandler._unsubscribe (line 37)
- AUGMENTED_ASSIGNMENT in EventsHandler._unsubscribe (line 38)
- FOR in EventsHandler._unsubscribe (line 40)
- FOR in EventsHandler._unsubscribe (line 43)

## Name references

- TYPE_CHECKING in events_handler (line 6)
- tuple in EventsHandler._getCallbacks (line 14)
- tuple in EventsHandler._getListeners (line 17)
- tuple in EventsHandler._getEvents (line 20)
- tuple in EventsHandler._getRestrictions (line 23)
- g_clientUpdateManager in EventsHandler._subscribe (line 26)
- dict in EventsHandler._subscribe (line 26)
- self in EventsHandler._subscribe (line 26)
- self in EventsHandler._subscribe (line 27)
- g_eventBus in EventsHandler._subscribe (line 28)
- eventBusArgs in EventsHandler._subscribe (line 28)
- self in EventsHandler._subscribe (line 30)
- g_eventBus in EventsHandler._subscribe (line 31)
- eventBusRestrictionArgs in EventsHandler._subscribe (line 31)
- self in EventsHandler._subscribe (line 33)
- handler in EventsHandler._subscribe (line 34)
- self in EventsHandler._unsubscribe (line 37)
- handler in EventsHandler._unsubscribe (line 38)
- self in EventsHandler._unsubscribe (line 40)
- g_eventBus in EventsHandler._unsubscribe (line 41)
- eventBusRestrictionArgs in EventsHandler._unsubscribe (line 41)
- self in EventsHandler._unsubscribe (line 43)
- g_eventBus in EventsHandler._unsubscribe (line 44)
- eventBusArgs in EventsHandler._unsubscribe (line 44)
- g_clientUpdateManager in EventsHandler._unsubscribe (line 46)
- self in EventsHandler._unsubscribe (line 46)
