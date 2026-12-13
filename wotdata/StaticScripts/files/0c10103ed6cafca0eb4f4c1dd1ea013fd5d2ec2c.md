# Static script analysis

- Source: scripts/client/vehicles/mechanics/mechanic_commands/mechanic_events.pyc
- Source type: loose
- Package: 
- SHA-1: 3aa27e9b27012262b85635d5c13181c0239e1a0f
- Status: **BYTECODE_DECOMPILED**
- Module: mechanic_events

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- MechanicCommandsEvents — class (line 12)
  - Bases: ClientEventsContainer; IMechanicCommandsEventsLogic
- MechanicCommandsEvents.__init__ — method (line 14)
  - Arguments: self; component
- MechanicCommandsEvents.destroy — method (line 19)
  - Arguments: self
- MechanicCommandsEvents.processMechanicCommand — method (line 24)
  - Arguments: self; command
- MechanicCommandsEvents._getComponent — method (line 27)
  - Arguments: self
- MechanicCommandsEvents._createEventsDebugger — method (line 33)
  - Arguments: self
- MechanicCommandsEventsDebugger — class (line 37)
  - Bases: ClientComponentEventsDebugger
- MechanicCommandsEventsDebugger._EVENTS_DEBUG_PREFIX — assignment (line 38)

## Imports and inheritance

- mechanic_events -> __future__ (IMPORTS, line 2)
- mechanic_events -> typing (IMPORTS, line 3)
- mechanic_events -> weakref (IMPORTS, line 4)
- mechanic_events -> events_containers.common.containers (IMPORTS, line 5)
- mechanic_events -> events_containers.components.common (IMPORTS, line 6)
- mechanic_events -> vehicles.mechanics.mechanic_commands.mechanic_interfaces (IMPORTS, line 7)
- mechanic_events -> vehicles.mechanics.mechanic_constants (IMPORTS, line 9)
- mechanic_events -> vehicles.mechanics.mechanic_commands.mechanic_interfaces (IMPORTS, line 10)
- mechanic_events.MechanicCommandsEvents -> ClientEventsContainer (INHERITS, line 12)
- mechanic_events.MechanicCommandsEvents -> IMechanicCommandsEventsLogic (INHERITS, line 12)
- mechanic_events.MechanicCommandsEventsDebugger -> ClientComponentEventsDebugger (INHERITS, line 37)

## Function and method calls

- MechanicCommandsEvents.__init__ -> super().__init__ (line 15)
- MechanicCommandsEvents.__init__ -> super (line 15)
- MechanicCommandsEvents.__init__ -> weakref.ref (line 16)
- MechanicCommandsEvents.__init__ -> self._createEvent (line 17)
- MechanicCommandsEvents.destroy -> super().destroy (line 21)
- MechanicCommandsEvents.destroy -> super (line 21)
- MechanicCommandsEvents.processMechanicCommand -> self.onMechanicCommand (line 25)
- MechanicCommandsEvents._getComponent -> self.__componentRef (line 29)
- MechanicCommandsEvents._createEventsDebugger -> MechanicCommandsEventsDebugger (line 34)
- MechanicCommandsEvents._createEventsDebugger -> self._getComponent (line 34)

## Attribute access

- typing.TYPE_CHECKING [LOAD] (line 8)
- super().__init__ [LOAD] (line 15)
- self.__componentRef [STORE] (line 16)
- weakref.ref [LOAD] (line 16)
- self.onMechanicCommand [STORE] (line 17)
- self._createEvent [LOAD] (line 17)
- self.__componentRef [STORE] (line 20)
- super().destroy [LOAD] (line 21)
- self.onMechanicCommand [LOAD] (line 25)
- self.__componentRef [LOAD] (line 28)
- self.__componentRef [LOAD] (line 29)
- self._getComponent [LOAD] (line 34)

## Control flow and exception handling

- IF in mechanic_events (line 8)
- ATTRIBUTE_ASSIGNMENT in MechanicCommandsEvents.__init__ (line 16)
- ATTRIBUTE_ASSIGNMENT in MechanicCommandsEvents.__init__ (line 17)
- ATTRIBUTE_ASSIGNMENT in MechanicCommandsEvents.destroy (line 20)
- RETURN in MechanicCommandsEvents.destroy (line 22)
- IF in MechanicCommandsEvents._getComponent (line 28)
- RETURN in MechanicCommandsEvents._getComponent (line 29)
- RETURN in MechanicCommandsEvents._getComponent (line 31)
- RETURN in MechanicCommandsEvents._createEventsDebugger (line 34)

## Name references

- typing in mechanic_events (line 8)
- super in MechanicCommandsEvents.__init__ (line 15)
- MechanicCommandsEvents in MechanicCommandsEvents.__init__ (line 15)
- self in MechanicCommandsEvents.__init__ (line 15)
- self in MechanicCommandsEvents.__init__ (line 16)
- weakref in MechanicCommandsEvents.__init__ (line 16)
- component in MechanicCommandsEvents.__init__ (line 16)
- self in MechanicCommandsEvents.__init__ (line 17)
- self in MechanicCommandsEvents.__init__ (line 17)
- self in MechanicCommandsEvents.destroy (line 20)
- None in MechanicCommandsEvents.destroy (line 20)
- super in MechanicCommandsEvents.destroy (line 21)
- MechanicCommandsEvents in MechanicCommandsEvents.destroy (line 21)
- self in MechanicCommandsEvents.destroy (line 21)
- self in MechanicCommandsEvents.processMechanicCommand (line 25)
- command in MechanicCommandsEvents.processMechanicCommand (line 25)
- self in MechanicCommandsEvents._getComponent (line 28)
- None in MechanicCommandsEvents._getComponent (line 28)
- self in MechanicCommandsEvents._getComponent (line 29)
- MechanicCommandsEventsDebugger in MechanicCommandsEvents._createEventsDebugger (line 34)
- self in MechanicCommandsEvents._createEventsDebugger (line 34)
- self in MechanicCommandsEvents._createEventsDebugger (line 34)
