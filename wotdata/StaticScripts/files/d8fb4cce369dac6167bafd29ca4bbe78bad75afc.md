# Static script analysis

- Source: scripts/common/events_container.pyc
- Source type: loose
- Package: 
- SHA-1: 525c1bd28f53903b953e1dc26b095417aded3f89
- Status: **BYTECODE_DECOMPILED**
- Module: events_container

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- EventsContainer — class (line 10)
  - Bases: object
- EventsContainer.__slots__ — assignment (line 11)
- EventsContainer.__init__ — method (line 13)
  - Arguments: self
- EventsContainer.attachCoreEvents — method (line 20)
  - Arguments: self
- EventsContainer.clear — method (line 23)
  - Arguments: self
- EventsContainer.destroy — method (line 26)
  - Arguments: self
- EventsContainer.debugEvents — method (line 33)
  - Arguments: self
- EventsContainer._createEvent — method (line 36)
  - Arguments: self
- EventsContainer._createSynchronousEvent — method (line 39)
  - Arguments: self
- EventsContainer._createUnsafeEvent — method (line 42)
  - Arguments: self
- EventsContainer._createContextEvent — method (line 45)
  - Arguments: self
- EventsContainer._createEventsDebugger — method (line 48)
  - Arguments: self
- EventsContainer._createCoreIntegration — method (line 51)
  - Arguments: self

## Imports and inheritance

- events_container -> __future__ (IMPORTS, line 2)
- events_container -> typing (IMPORTS, line 3)
- events_container -> Event (IMPORTS, line 4)
- events_container -> synchronous_event (IMPORTS, line 5)
- events_container -> events_debugger (IMPORTS, line 6)
- events_container -> events_handler (IMPORTS, line 8)
- events_container.EventsContainer -> object (INHERITS, line 10)

## Function and method calls

- EventsContainer.__init__ -> EventManager (line 14)
- EventsContainer.__init__ -> self._createEvent (line 15)
- EventsContainer.attachCoreEvents -> self._createCoreIntegration (line 21)
- EventsContainer.clear -> self._eventManager.clear (line 24)
- EventsContainer.destroy -> self.onEventsContainerDestroy (line 27)
- EventsContainer.destroy -> self.clear (line 30)
- EventsContainer.debugEvents -> self._createEventsDebugger (line 34)
- EventsContainer._createEvent -> SafeEvent (line 37)
- EventsContainer._createSynchronousEvent -> SynchronousEvent (line 40)
- EventsContainer._createUnsafeEvent -> Event (line 43)
- EventsContainer._createContextEvent -> ContextEvent (line 46)
- EventsContainer._createEventsDebugger -> EventsDebugger (line 49)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 7)
- self._eventManager [STORE] (line 14)
- self.onEventsContainerDestroy [STORE] (line 15)
- self._createEvent [LOAD] (line 15)
- self._coreIntegration [STORE] (line 16)
- self._debugger [STORE] (line 17)
- self._coreIntegration [STORE] (line 21)
- self._coreIntegration [LOAD] (line 21)
- self._createCoreIntegration [LOAD] (line 21)
- self._eventManager.clear [LOAD] (line 24)
- self._eventManager [LOAD] (line 24)
- self.onEventsContainerDestroy [LOAD] (line 27)
- self._coreIntegration [STORE] (line 28)
- self._debugger [STORE] (line 29)
- self.clear [LOAD] (line 30)
- self._debugger [STORE] (line 34)
- self._debugger [LOAD] (line 34)
- self._createEventsDebugger [LOAD] (line 34)
- self._eventManager [LOAD] (line 37)
- self._eventManager [LOAD] (line 40)
- self._eventManager [LOAD] (line 43)
- self._eventManager [LOAD] (line 46)

## Control flow and exception handling

- IF in events_container (line 7)
- ATTRIBUTE_ASSIGNMENT in EventsContainer.__init__ (line 14)
- ATTRIBUTE_ASSIGNMENT in EventsContainer.__init__ (line 15)
- ATTRIBUTE_ASSIGNMENT in EventsContainer.__init__ (line 16)
- ATTRIBUTE_ASSIGNMENT in EventsContainer.__init__ (line 17)
- RETURN in EventsContainer.__init__ (line 18)
- ATTRIBUTE_ASSIGNMENT in EventsContainer.attachCoreEvents (line 21)
- ATTRIBUTE_ASSIGNMENT in EventsContainer.destroy (line 28)
- ATTRIBUTE_ASSIGNMENT in EventsContainer.destroy (line 29)
- RETURN in EventsContainer.destroy (line 31)
- ATTRIBUTE_ASSIGNMENT in EventsContainer.debugEvents (line 34)
- RETURN in EventsContainer._createEvent (line 37)
- RETURN in EventsContainer._createSynchronousEvent (line 40)
- RETURN in EventsContainer._createUnsafeEvent (line 43)
- RETURN in EventsContainer._createContextEvent (line 46)
- RETURN in EventsContainer._createEventsDebugger (line 49)
- RETURN in EventsContainer._createCoreIntegration (line 52)

## Name references

- typing in events_container (line 7)
- self in EventsContainer.__init__ (line 14)
- EventManager in EventsContainer.__init__ (line 14)
- self in EventsContainer.__init__ (line 15)
- self in EventsContainer.__init__ (line 15)
- self in EventsContainer.__init__ (line 16)
- None in EventsContainer.__init__ (line 16)
- self in EventsContainer.__init__ (line 17)
- None in EventsContainer.__init__ (line 17)
- self in EventsContainer.attachCoreEvents (line 21)
- self in EventsContainer.attachCoreEvents (line 21)
- self in EventsContainer.attachCoreEvents (line 21)
- self in EventsContainer.clear (line 24)
- self in EventsContainer.destroy (line 27)
- self in EventsContainer.destroy (line 27)
- self in EventsContainer.destroy (line 28)
- None in EventsContainer.destroy (line 28)
- self in EventsContainer.destroy (line 29)
- None in EventsContainer.destroy (line 29)
- self in EventsContainer.destroy (line 30)
- self in EventsContainer.debugEvents (line 34)
- self in EventsContainer.debugEvents (line 34)
- self in EventsContainer.debugEvents (line 34)
- SafeEvent in EventsContainer._createEvent (line 37)
- self in EventsContainer._createEvent (line 37)
- SynchronousEvent in EventsContainer._createSynchronousEvent (line 40)
- self in EventsContainer._createSynchronousEvent (line 40)
- Event in EventsContainer._createUnsafeEvent (line 43)
- self in EventsContainer._createUnsafeEvent (line 43)
- ContextEvent in EventsContainer._createContextEvent (line 46)
- self in EventsContainer._createContextEvent (line 46)
- EventsDebugger in EventsContainer._createEventsDebugger (line 49)
- self in EventsContainer._createEventsDebugger (line 49)
- None in EventsContainer._createCoreIntegration (line 52)
