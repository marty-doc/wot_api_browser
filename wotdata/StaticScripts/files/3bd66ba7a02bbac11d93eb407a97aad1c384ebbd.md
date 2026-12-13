# Static script analysis

- Source: scripts/client/gui/prb_control/entities/special_mode/pre_queue/ctx.py
- Source type: loose
- Package: 
- SHA-1: d07586a20618bf3a4671604d623db3b0ab2b0320
- Status: **SOURCE_PARSED**
- Module: ctx

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SpecialModeQueueCtx — class (line 5)
  - Bases: QueueCtx
  - Decorators: Call(func=Attribute(value=Name(id='ReprInjector', ctx=Load()), attr='withParent', ctx=Load()), args=[Tuple(elts=[Str(s='getVehicleInventoryID'), Str(s='vInvID')], ctx=Load()), Tuple(elts=[Str(s='getWaitingID'), Str(s='waitingID')], ctx=Load())], keywords=[], starargs=None, kwargs=None)
- SpecialModeQueueCtx.__init__ — method (line 9)
  - Arguments: self; entityType; vInventoryID; waitingID
  - Defaults: Str(s='')
- SpecialModeQueueCtx.getVehicleInventoryID — method (line 13)
  - Arguments: self

## Imports and inheritance

- ctx -> gui.prb_control.entities.base.pre_queue.ctx (IMPORTS, line 2)
- ctx -> gui.shared.utils.decorators (IMPORTS, line 3)
- ctx.SpecialModeQueueCtx -> QueueCtx (INHERITS, line 5)

## Function and method calls

- SpecialModeQueueCtx.__init__ -> super().__init__ (line 10)
- SpecialModeQueueCtx.__init__ -> super (line 10)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self.__vInventoryID [STORE] (line 11)
- self.__vInventoryID [LOAD] (line 14)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in SpecialModeQueueCtx.__init__ (line 11)
- RETURN in SpecialModeQueueCtx.getVehicleInventoryID (line 14)

## Name references

- super in SpecialModeQueueCtx.__init__ (line 10)
- SpecialModeQueueCtx in SpecialModeQueueCtx.__init__ (line 10)
- self in SpecialModeQueueCtx.__init__ (line 10)
- entityType in SpecialModeQueueCtx.__init__ (line 10)
- waitingID in SpecialModeQueueCtx.__init__ (line 10)
- self in SpecialModeQueueCtx.__init__ (line 11)
- vInventoryID in SpecialModeQueueCtx.__init__ (line 11)
- self in SpecialModeQueueCtx.getVehicleInventoryID (line 14)
