# Static script analysis

- Source: scripts/client/resource_well/notification/actions_handlers.pyc
- Source type: loose
- Package: 
- SHA-1: 876954c839c05f375e12a2fd53889b45bad098f9
- Status: **BYTECODE_DECOMPILED**
- Module: actions_handlers

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- OpenResourceWellProgressionStartWindow — class (line 7)
  - Bases: NavigationDisabledActionHandler
- OpenResourceWellProgressionStartWindow.getNotType — classmethod (line 9)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())
- OpenResourceWellProgressionStartWindow.getActions — classmethod (line 13)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())
- OpenResourceWellProgressionStartWindow.doAction — method (line 17)
  - Arguments: self; model; entityID; action
- OpenResourceWellProgressionWindow — class (line 21)
  - Bases: NavigationDisabledActionHandler
- OpenResourceWellProgressionWindow.getNotType — classmethod (line 23)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())
- OpenResourceWellProgressionWindow.getActions — classmethod (line 27)
  - Arguments: cls
  - Decorators: Name(id='classmethod', ctx=Load())
- OpenResourceWellProgressionWindow.doAction — method (line 31)
  - Arguments: self; model; entityID; action

## Imports and inheritance

- actions_handlers -> __future__ (IMPORTS, line 2)
- actions_handlers -> notification.actions_handlers (IMPORTS, line 3)
- actions_handlers -> notification.settings (IMPORTS, line 4)
- actions_handlers -> resource_well.gui.shared.event_dispatcher (IMPORTS, line 5)
- actions_handlers.OpenResourceWellProgressionStartWindow -> NavigationDisabledActionHandler (INHERITS, line 7)
- actions_handlers.OpenResourceWellProgressionWindow -> NavigationDisabledActionHandler (INHERITS, line 21)

## Function and method calls

- OpenResourceWellProgressionStartWindow.doAction -> showMainWindow (line 18)
- OpenResourceWellProgressionWindow.doAction -> showMainWindow (line 32)

## Attribute access

- NOTIFICATION_TYPE.RESOURCE_WELL_START [LOAD] (line 11)
- NOTIFICATION_TYPE.MESSAGE [LOAD] (line 25)

## Control flow and exception handling

- RETURN in OpenResourceWellProgressionStartWindow.getNotType (line 11)
- RETURN in OpenResourceWellProgressionStartWindow.getActions (line 15)
- RETURN in OpenResourceWellProgressionWindow.getNotType (line 25)
- RETURN in OpenResourceWellProgressionWindow.getActions (line 29)

## Name references

- NOTIFICATION_TYPE in OpenResourceWellProgressionStartWindow.getNotType (line 11)
- showMainWindow in OpenResourceWellProgressionStartWindow.doAction (line 18)
- NOTIFICATION_TYPE in OpenResourceWellProgressionWindow.getNotType (line 25)
- showMainWindow in OpenResourceWellProgressionWindow.doAction (line 32)
