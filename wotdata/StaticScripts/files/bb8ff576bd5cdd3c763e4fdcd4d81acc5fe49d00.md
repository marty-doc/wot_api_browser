# Static script analysis

- Source: scripts/client/gui/prb_control/factories/composite.py
- Source type: loose
- Package: 
- SHA-1: 202c93bb94b5b6d3a1e5b97efd8db086bae80bf7
- Status: **SOURCE_PARSED**
- Module: composite

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _ORDER_TO_CREATE — assignment (line 9)
- ControlFactoryComposite — class (line 11)
  - Bases: ControlFactory
- ControlFactoryComposite.__init__ — method (line 13)
  - Arguments: self
- ControlFactoryComposite.clear — method (line 18)
  - Arguments: self
- ControlFactoryComposite.get — method (line 21)
  - Arguments: self; ctrlType
- ControlFactoryComposite.createEntry — method (line 27)
  - Arguments: self; ctx
- ControlFactoryComposite.createEntry.ctrlType — assignment (line 28)
- ControlFactoryComposite.createEntryByAction — method (line 35)
  - Arguments: self; action
- ControlFactoryComposite.createEntryByAction.result — assignment (line 37)
- ControlFactoryComposite.createEntity — method (line 43)
  - Arguments: self; ctx
- ControlFactoryComposite.createEntity.result — assignment (line 45)
- ControlFactoryComposite.createLeaveCtx — method (line 51)
  - Arguments: self; flags; entityType
  - Defaults: Attribute(value=Name(id='FUNCTIONAL_FLAG', ctx=Load()), attr='UNDEFINED', ctx=Load()); Num(n=0)
- ControlFactoryComposite.createStateEntity — method (line 54)
  - Arguments: self; entity

## Imports and inheritance

- composite -> debug_utils (IMPORTS, line 2)
- composite -> gui.prb_control.factories.ControlFactory (IMPORTS, line 3)
- composite -> gui.prb_control.factories.PreQueueFactory (IMPORTS, line 4)
- composite -> gui.prb_control.factories.LegacyFactory (IMPORTS, line 5)
- composite -> gui.prb_control.factories.UnitFactory (IMPORTS, line 6)
- composite -> gui.prb_control.settings (IMPORTS, line 7)
- composite -> soft_exception (IMPORTS, line 8)
- composite.ControlFactoryComposite -> ControlFactory (INHERITS, line 11)

## Function and method calls

- ControlFactoryComposite.__init__ -> LegacyFactory (line 14)
- ControlFactoryComposite.__init__ -> UnitFactory (line 15)
- ControlFactoryComposite.__init__ -> PreQueueFactory (line 16)
- ControlFactoryComposite.clear -> self.__factories.clear (line 19)
- ControlFactoryComposite.createEntry -> ctx.getCtrlType (line 28)
- ControlFactoryComposite.createEntry -> self.__factories.createEntry (line 30)
- ControlFactoryComposite.createEntry -> LOG_ERROR (line 32)
- ControlFactoryComposite.createEntryByAction -> self.__factories.createEntryByAction (line 37)
- ControlFactoryComposite.createEntity -> self.__factories.createEntity (line 45)
- ControlFactoryComposite.createLeaveCtx -> SoftException (line 52)
- ControlFactoryComposite.createStateEntity -> SoftException (line 55)

## Attribute access

- CTRL_ENTITY_TYPE.LEGACY [LOAD] (line 9)
- CTRL_ENTITY_TYPE.UNIT [LOAD] (line 9)
- CTRL_ENTITY_TYPE.PREQUEUE [LOAD] (line 9)
- self.__factories [STORE] (line 14)
- CTRL_ENTITY_TYPE.LEGACY [LOAD] (line 14)
- CTRL_ENTITY_TYPE.UNIT [LOAD] (line 15)
- CTRL_ENTITY_TYPE.PREQUEUE [LOAD] (line 16)
- self.__factories.clear [LOAD] (line 19)
- self.__factories [LOAD] (line 19)
- self.__factories [LOAD] (line 22)
- self.__factories [LOAD] (line 23)
- ctx.getCtrlType [LOAD] (line 28)
- self.__factories [LOAD] (line 29)
- self.__factories.createEntry [LOAD] (line 30)
- self.__factories [LOAD] (line 30)
- self.__factories.createEntryByAction [LOAD] (line 37)
- self.__factories [LOAD] (line 37)
- self.__factories.createEntity [LOAD] (line 45)
- self.__factories [LOAD] (line 45)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in ControlFactoryComposite.__init__ (line 14)
- IF in ControlFactoryComposite.get (line 22)
- RETURN in ControlFactoryComposite.get (line 23)
- RETURN in ControlFactoryComposite.get (line 25)
- IF in ControlFactoryComposite.createEntry (line 29)
- RETURN in ControlFactoryComposite.createEntry (line 30)
- RETURN in ControlFactoryComposite.createEntry (line 33)
- FOR in ControlFactoryComposite.createEntryByAction (line 36)
- IF in ControlFactoryComposite.createEntryByAction (line 38)
- RETURN in ControlFactoryComposite.createEntryByAction (line 39)
- RETURN in ControlFactoryComposite.createEntryByAction (line 41)
- FOR in ControlFactoryComposite.createEntity (line 44)
- IF in ControlFactoryComposite.createEntity (line 46)
- RETURN in ControlFactoryComposite.createEntity (line 47)
- RETURN in ControlFactoryComposite.createEntity (line 49)
- RAISE in ControlFactoryComposite.createLeaveCtx (line 52)
- RAISE in ControlFactoryComposite.createStateEntity (line 55)

## Name references

- CTRL_ENTITY_TYPE in composite (line 9)
- CTRL_ENTITY_TYPE in composite (line 9)
- CTRL_ENTITY_TYPE in composite (line 9)
- self in ControlFactoryComposite.__init__ (line 14)
- CTRL_ENTITY_TYPE in ControlFactoryComposite.__init__ (line 14)
- CTRL_ENTITY_TYPE in ControlFactoryComposite.__init__ (line 15)
- CTRL_ENTITY_TYPE in ControlFactoryComposite.__init__ (line 16)
- LegacyFactory in ControlFactoryComposite.__init__ (line 14)
- UnitFactory in ControlFactoryComposite.__init__ (line 15)
- PreQueueFactory in ControlFactoryComposite.__init__ (line 16)
- self in ControlFactoryComposite.clear (line 19)
- ctrlType in ControlFactoryComposite.get (line 22)
- self in ControlFactoryComposite.get (line 22)
- self in ControlFactoryComposite.get (line 23)
- ctrlType in ControlFactoryComposite.get (line 23)
- None in ControlFactoryComposite.get (line 25)
- ctx in ControlFactoryComposite.createEntry (line 28)
- ctrlType in ControlFactoryComposite.createEntry (line 29)
- self in ControlFactoryComposite.createEntry (line 29)
- self in ControlFactoryComposite.createEntry (line 30)
- ctrlType in ControlFactoryComposite.createEntry (line 30)
- ctx in ControlFactoryComposite.createEntry (line 30)
- LOG_ERROR in ControlFactoryComposite.createEntry (line 32)
- ctx in ControlFactoryComposite.createEntry (line 32)
- None in ControlFactoryComposite.createEntry (line 33)
- _ORDER_TO_CREATE in ControlFactoryComposite.createEntryByAction (line 36)
- self in ControlFactoryComposite.createEntryByAction (line 37)
- ctrlType in ControlFactoryComposite.createEntryByAction (line 37)
- action in ControlFactoryComposite.createEntryByAction (line 37)
- result in ControlFactoryComposite.createEntryByAction (line 38)
- None in ControlFactoryComposite.createEntryByAction (line 38)
- result in ControlFactoryComposite.createEntryByAction (line 39)
- _ORDER_TO_CREATE in ControlFactoryComposite.createEntity (line 44)
- self in ControlFactoryComposite.createEntity (line 45)
- ctrlType in ControlFactoryComposite.createEntity (line 45)
- ctx in ControlFactoryComposite.createEntity (line 45)
- result in ControlFactoryComposite.createEntity (line 46)
- None in ControlFactoryComposite.createEntity (line 46)
- result in ControlFactoryComposite.createEntity (line 47)
- SoftException in ControlFactoryComposite.createLeaveCtx (line 52)
- SoftException in ControlFactoryComposite.createStateEntity (line 55)
