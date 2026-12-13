# Static script analysis

- Source: scripts/client/avatar_components/triggers_controller.pyc
- Source type: loose
- Package: 
- SHA-1: d23c905c0c3987ea60b955d2e2377143f4e31dc8
- Status: **BYTECODE_DECOMPILED**
- Module: triggers_controller

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TriggersController — class (line 5)
  - Bases: object
- TriggersController.__init__ — method (line 7)
  - Arguments: self
- TriggersController.onBecomePlayer — method (line 11)
  - Arguments: self
- TriggersController.onBecomeNonPlayer — method (line 14)
  - Arguments: self
- TriggersController.externalTrigger — method (line 17)
  - Arguments: self; eventId; extra
- TriggersController.handleKey — method (line 22)
  - Arguments: self; isDown; key; mods

## Imports and inheritance

- triggers_controller -> __future__ (IMPORTS, line 2)
- triggers_controller -> Event (IMPORTS, line 3)
- triggers_controller.TriggersController -> object (INHERITS, line 5)

## Function and method calls

- TriggersController.__init__ -> Event.Event (line 9)
- TriggersController.externalTrigger -> self.onTrigger (line 20)

## Attribute access

- self.__enabled [STORE] (line 8)
- self.onTrigger [STORE] (line 9)
- Event.Event [LOAD] (line 9)
- self.__enabled [STORE] (line 12)
- self.__enabled [STORE] (line 15)
- self.__enabled [LOAD] (line 18)
- self.onTrigger [LOAD] (line 20)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in TriggersController.__init__ (line 8)
- ATTRIBUTE_ASSIGNMENT in TriggersController.__init__ (line 9)
- ATTRIBUTE_ASSIGNMENT in TriggersController.onBecomePlayer (line 12)
- ATTRIBUTE_ASSIGNMENT in TriggersController.onBecomeNonPlayer (line 15)
- IF in TriggersController.externalTrigger (line 18)
- RETURN in TriggersController.externalTrigger (line 19)

## Name references

- self in TriggersController.__init__ (line 8)
- False in TriggersController.__init__ (line 8)
- self in TriggersController.__init__ (line 9)
- Event in TriggersController.__init__ (line 9)
- self in TriggersController.onBecomePlayer (line 12)
- True in TriggersController.onBecomePlayer (line 12)
- self in TriggersController.onBecomeNonPlayer (line 15)
- False in TriggersController.onBecomeNonPlayer (line 15)
- self in TriggersController.externalTrigger (line 18)
- self in TriggersController.externalTrigger (line 20)
- eventId in TriggersController.externalTrigger (line 20)
- extra in TriggersController.externalTrigger (line 20)
