# Static script analysis

- Source: scripts/client/gui/prb_control/entities/ranked/pre_queue/ctx.py
- Source type: loose
- Package: 
- SHA-1: 6ff3787e22e72137f2a15fc625a805fe97752de1
- Status: **SOURCE_PARSED**
- Module: ctx

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RankedQueueCtx — class (line 6)
  - Bases: QueueCtx
  - Decorators: Call(func=Attribute(value=Name(id='ReprInjector', ctx=Load()), attr='withParent', ctx=Load()), args=[Tuple(elts=[Str(s='getVehicleInventoryID'), Str(s='vInvID')], ctx=Load()), Tuple(elts=[Str(s='getWaitingID'), Str(s='waitingID')], ctx=Load())], keywords=[], starargs=None, kwargs=None)
- RankedQueueCtx.__init__ — method (line 10)
  - Arguments: self; vInventoryID; waitingID
  - Defaults: Str(s='')
- RankedQueueCtx.getVehicleInventoryID — method (line 14)
  - Arguments: self

## Imports and inheritance

- ctx -> constants (IMPORTS, line 2)
- ctx -> gui.prb_control.entities.base.pre_queue.ctx (IMPORTS, line 3)
- ctx -> gui.shared.utils.decorators (IMPORTS, line 4)
- ctx.RankedQueueCtx -> QueueCtx (INHERITS, line 6)

## Function and method calls

- RankedQueueCtx.__init__ -> super().__init__ (line 11)
- RankedQueueCtx.__init__ -> super (line 11)

## Attribute access

- super().__init__ [LOAD] (line 11)
- QUEUE_TYPE.RANKED [LOAD] (line 11)
- self.__vInventoryID [STORE] (line 12)
- self.__vInventoryID [LOAD] (line 15)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in RankedQueueCtx.__init__ (line 12)
- RETURN in RankedQueueCtx.getVehicleInventoryID (line 15)

## Name references

- super in RankedQueueCtx.__init__ (line 11)
- RankedQueueCtx in RankedQueueCtx.__init__ (line 11)
- self in RankedQueueCtx.__init__ (line 11)
- QUEUE_TYPE in RankedQueueCtx.__init__ (line 11)
- waitingID in RankedQueueCtx.__init__ (line 11)
- self in RankedQueueCtx.__init__ (line 12)
- vInventoryID in RankedQueueCtx.__init__ (line 12)
- self in RankedQueueCtx.getVehicleInventoryID (line 15)
