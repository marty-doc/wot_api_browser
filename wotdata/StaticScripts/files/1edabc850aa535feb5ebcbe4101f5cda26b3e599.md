# Static script analysis

- Source: scripts/client/last_stand/gui/prb_control/entities/pre_queue/ctx.py
- Source type: loose
- Package: 
- SHA-1: bc52f56014fb1d24e6b20b5e36434d7ac1beed3e
- Status: **SOURCE_PARSED**
- Module: ctx

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- LastStandQueueCtx — class (line 6)
  - Bases: QueueCtx
  - Decorators: Call(func=Attribute(value=Name(id='ReprInjector', ctx=Load()), attr='withParent', ctx=Load()), args=[Tuple(elts=[Str(s='getVehicleInventoryID'), Str(s='vInvID')], ctx=Load())], keywords=[], starargs=None, kwargs=None)
- LastStandQueueCtx.__init__ — method (line 10)
  - Arguments: self; vehInvID; entityType; waitingID
  - Defaults: Str(s='')
- LastStandQueueCtx.getVehicleInventoryID — method (line 14)
  - Arguments: self

## Imports and inheritance

- ctx -> __future__ (IMPORTS, line 2)
- ctx -> gui.prb_control.entities.base.pre_queue.ctx (IMPORTS, line 3)
- ctx -> gui.shared.utils.decorators (IMPORTS, line 4)
- ctx.LastStandQueueCtx -> QueueCtx (INHERITS, line 6)

## Function and method calls

- LastStandQueueCtx.__init__ -> super().__init__ (line 11)
- LastStandQueueCtx.__init__ -> super (line 11)

## Attribute access

- super().__init__ [LOAD] (line 11)
- self.__vehInvID [STORE] (line 12)
- self.__vehInvID [LOAD] (line 15)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in LastStandQueueCtx.__init__ (line 12)
- RETURN in LastStandQueueCtx.getVehicleInventoryID (line 15)

## Name references

- super in LastStandQueueCtx.__init__ (line 11)
- LastStandQueueCtx in LastStandQueueCtx.__init__ (line 11)
- self in LastStandQueueCtx.__init__ (line 11)
- entityType in LastStandQueueCtx.__init__ (line 11)
- waitingID in LastStandQueueCtx.__init__ (line 11)
- self in LastStandQueueCtx.__init__ (line 12)
- vehInvID in LastStandQueueCtx.__init__ (line 12)
- self in LastStandQueueCtx.getVehicleInventoryID (line 15)
