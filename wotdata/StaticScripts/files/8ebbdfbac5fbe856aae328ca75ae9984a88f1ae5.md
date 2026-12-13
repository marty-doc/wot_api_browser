# Static script analysis

- Source: scripts/client/frontline/gui/prb_control/entities/epic/pre_queue/ctx.py
- Source type: loose
- Package: 
- SHA-1: f9e44d6ff6c570b66bd6467d784e872d787f3140
- Status: **SOURCE_PARSED**
- Module: ctx

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- EpicQueueCtx — class (line 7)
  - Bases: QueueCtx
  - Decorators: Call(func=Attribute(value=Name(id='ReprInjector', ctx=Load()), attr='withParent', ctx=Load()), args=[Tuple(elts=[Str(s='getVehicleInventoryID'), Str(s='vInvID')], ctx=Load()), Tuple(elts=[Str(s='getGamePlayMask'), Str(s='gamePlayMask')], ctx=Load()), Tuple(elts=[Str(s='getWaitingID'), Str(s='waitingID')], ctx=Load())], keywords=[], starargs=None, kwargs=None)
- EpicQueueCtx.__init__ — method (line 11)
  - Arguments: self; vInventoryID; waitingID
  - Defaults: Str(s='')
- EpicQueueCtx.getVehicleInventoryID — method (line 15)
  - Arguments: self

## Imports and inheritance

- ctx -> __future__ (IMPORTS, line 2)
- ctx -> constants (IMPORTS, line 3)
- ctx -> gui.prb_control.entities.base.pre_queue.ctx (IMPORTS, line 4)
- ctx -> gui.shared.utils.decorators (IMPORTS, line 5)
- ctx.EpicQueueCtx -> QueueCtx (INHERITS, line 7)

## Function and method calls

- EpicQueueCtx.__init__ -> super().__init__ (line 12)
- EpicQueueCtx.__init__ -> super (line 12)

## Attribute access

- super().__init__ [LOAD] (line 12)
- QUEUE_TYPE.EPIC [LOAD] (line 12)
- self.__vInventoryID [STORE] (line 13)
- self.__vInventoryID [LOAD] (line 16)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in EpicQueueCtx.__init__ (line 13)
- RETURN in EpicQueueCtx.getVehicleInventoryID (line 16)

## Name references

- super in EpicQueueCtx.__init__ (line 12)
- EpicQueueCtx in EpicQueueCtx.__init__ (line 12)
- self in EpicQueueCtx.__init__ (line 12)
- QUEUE_TYPE in EpicQueueCtx.__init__ (line 12)
- waitingID in EpicQueueCtx.__init__ (line 12)
- self in EpicQueueCtx.__init__ (line 13)
- vInventoryID in EpicQueueCtx.__init__ (line 13)
- self in EpicQueueCtx.getVehicleInventoryID (line 16)
