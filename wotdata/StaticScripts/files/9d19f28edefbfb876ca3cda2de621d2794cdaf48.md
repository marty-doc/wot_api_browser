# Static script analysis

- Source: scripts/client/gui/prb_control/entities/winback/pre_queue/ctx.pyc
- Source type: loose
- Package: 
- SHA-1: 2b544d3f3a7864d6974f6fc4d17f186fa02f8d35
- Status: **BYTECODE_DECOMPILED**
- Module: ctx

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- WinbackModeQueueCtx — class (line 6)
  - Bases: QueueCtx
  - Decorators: Call(func=Attribute(value=Name(id='ReprInjector', ctx=Load()), attr='withParent', ctx=Load()), args=[Tuple(elts=[Str(s='getVehicleInventoryID'), Str(s='vInvID')], ctx=Load()), Tuple(elts=[Str(s='getWaitingID'), Str(s='waitingID')], ctx=Load())], keywords=[], starargs=None, kwargs=None)
- WinbackModeQueueCtx.__init__ — method (line 10)
  - Arguments: self; vInventoryID; waitingID
  - Defaults: Str(s='')
- WinbackModeQueueCtx.getVehicleInventoryID — method (line 14)
  - Arguments: self

## Imports and inheritance

- ctx -> constants (IMPORTS, line 2)
- ctx -> gui.prb_control.entities.base.pre_queue.ctx (IMPORTS, line 3)
- ctx -> gui.shared.utils.decorators (IMPORTS, line 4)
- ctx.WinbackModeQueueCtx -> QueueCtx (INHERITS, line 6)

## Function and method calls

- WinbackModeQueueCtx.__init__ -> super().__init__ (line 11)
- WinbackModeQueueCtx.__init__ -> super (line 11)

## Attribute access

- super().__init__ [LOAD] (line 11)
- QUEUE_TYPE.WINBACK [LOAD] (line 11)
- self.__vInventoryID [STORE] (line 12)
- self.__vInventoryID [LOAD] (line 15)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in WinbackModeQueueCtx.__init__ (line 12)
- RETURN in WinbackModeQueueCtx.getVehicleInventoryID (line 15)

## Name references

- super in WinbackModeQueueCtx.__init__ (line 11)
- WinbackModeQueueCtx in WinbackModeQueueCtx.__init__ (line 11)
- self in WinbackModeQueueCtx.__init__ (line 11)
- QUEUE_TYPE in WinbackModeQueueCtx.__init__ (line 11)
- waitingID in WinbackModeQueueCtx.__init__ (line 11)
- self in WinbackModeQueueCtx.__init__ (line 12)
- vInventoryID in WinbackModeQueueCtx.__init__ (line 12)
- self in WinbackModeQueueCtx.getVehicleInventoryID (line 15)
