# Static script analysis

- Source: scripts/client/gui/prb_control/factories/ControlFactory.pyc
- Source type: loose
- Package: 
- SHA-1: bc5326367be46b81567819660ec11fe8818fbce0
- Status: **BYTECODE_DECOMPILED**
- Module: ControlFactory

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ControlFactory — class (line 6)
  - Bases: object
- ControlFactory.__del__ — method (line 8)
  - Arguments: self
- ControlFactory.createEntry — method (line 11)
  - Arguments: self; ctx
- ControlFactory.createEntryByAction — method (line 14)
  - Arguments: self; action
- ControlFactory.createEntity — method (line 17)
  - Arguments: self; ctx
- ControlFactory.createPlayerInfo — method (line 20)
  - Arguments: self; entity
- ControlFactory.createStateEntity — method (line 23)
  - Arguments: self; entity
- ControlFactory.createLeaveCtx — method (line 26)
  - Arguments: self; flags; entityType
  - Defaults: Attribute(value=Name(id='FUNCTIONAL_FLAG', ctx=Load()), attr='UNDEFINED', ctx=Load()); Num(n=0)
- ControlFactory._createEntryByAction — classmethod (line 29)
  - Arguments: cls; action; available
  - Decorators: Name(id='classmethod', ctx=Load())
- ControlFactory._createEntryByAction.clazz — assignment (line 32)
- ControlFactory._createEntryByAction.result — assignment (line 33)
- ControlFactory._createEntryByType — classmethod (line 39)
  - Arguments: cls; entryType; available
  - Decorators: Name(id='classmethod', ctx=Load())
- ControlFactory._createEntryByType.clazz — assignment (line 42)
- ControlFactory._createEntityByType — classmethod (line 47)
  - Arguments: cls; entityType; available
  - Decorators: Name(id='classmethod', ctx=Load())
- ControlFactory._createEntityByType.clazz — assignment (line 50)

## Imports and inheritance

- ControlFactory -> debug_utils (IMPORTS, line 2)
- ControlFactory -> gui.prb_control.items (IMPORTS, line 3)
- ControlFactory -> gui.prb_control.settings (IMPORTS, line 4)
- ControlFactory.ControlFactory -> object (INHERITS, line 6)

## Function and method calls

- ControlFactory.__del__ -> LOG_DEBUG (line 9)
- ControlFactory.createPlayerInfo -> PlayerDecorator (line 21)
- ControlFactory._createEntryByAction -> clazz (line 33)
- ControlFactory._createEntryByAction -> result.configure (line 34)
- ControlFactory._createEntryByType -> clazz (line 43)
- ControlFactory._createEntityByType -> clazz (line 51)

## Attribute access

- action.actionName [LOAD] (line 31)
- action.actionName [LOAD] (line 32)
- result.configure [LOAD] (line 34)

## Control flow and exception handling

- RAISE in ControlFactory.createEntry (line 12)
- RAISE in ControlFactory.createEntryByAction (line 15)
- RAISE in ControlFactory.createEntity (line 18)
- RETURN in ControlFactory.createPlayerInfo (line 21)
- RAISE in ControlFactory.createStateEntity (line 24)
- RAISE in ControlFactory.createLeaveCtx (line 27)
- IF in ControlFactory._createEntryByAction (line 31)
- RETURN in ControlFactory._createEntryByAction (line 35)
- RETURN in ControlFactory._createEntryByAction (line 37)
- IF in ControlFactory._createEntryByType (line 41)
- RETURN in ControlFactory._createEntryByType (line 43)
- RETURN in ControlFactory._createEntryByType (line 45)
- IF in ControlFactory._createEntityByType (line 49)
- RETURN in ControlFactory._createEntityByType (line 51)
- RETURN in ControlFactory._createEntityByType (line 53)

## Name references

- LOG_DEBUG in ControlFactory.__del__ (line 9)
- self in ControlFactory.__del__ (line 9)
- NotImplementedError in ControlFactory.createEntry (line 12)
- NotImplementedError in ControlFactory.createEntryByAction (line 15)
- NotImplementedError in ControlFactory.createEntity (line 18)
- PlayerDecorator in ControlFactory.createPlayerInfo (line 21)
- NotImplementedError in ControlFactory.createStateEntity (line 24)
- NotImplementedError in ControlFactory.createLeaveCtx (line 27)
- action in ControlFactory._createEntryByAction (line 31)
- available in ControlFactory._createEntryByAction (line 31)
- available in ControlFactory._createEntryByAction (line 32)
- action in ControlFactory._createEntryByAction (line 32)
- clazz in ControlFactory._createEntryByAction (line 33)
- result in ControlFactory._createEntryByAction (line 34)
- action in ControlFactory._createEntryByAction (line 34)
- result in ControlFactory._createEntryByAction (line 35)
- None in ControlFactory._createEntryByAction (line 37)
- entryType in ControlFactory._createEntryByType (line 41)
- available in ControlFactory._createEntryByType (line 41)
- available in ControlFactory._createEntryByType (line 42)
- entryType in ControlFactory._createEntryByType (line 42)
- clazz in ControlFactory._createEntryByType (line 43)
- None in ControlFactory._createEntryByType (line 45)
- entityType in ControlFactory._createEntityByType (line 49)
- available in ControlFactory._createEntityByType (line 49)
- available in ControlFactory._createEntityByType (line 50)
- entityType in ControlFactory._createEntityByType (line 50)
- clazz in ControlFactory._createEntityByType (line 51)
- kwargs in ControlFactory._createEntityByType (line 51)
- None in ControlFactory._createEntityByType (line 53)
