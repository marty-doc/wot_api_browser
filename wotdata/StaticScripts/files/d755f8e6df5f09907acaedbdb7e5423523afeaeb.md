# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/components/video_cover_model.pyc
- Source type: loose
- Package: 
- SHA-1: 2cf76337ac604e92c190db6c689712c75758eede
- Status: **BYTECODE_DECOMPILED**
- Module: video_cover_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- VideoCoverModel — class (line 4)
  - Bases: ViewModel
- VideoCoverModel.__slots__ — assignment (line 5)
- VideoCoverModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=0); Num(n=1)
- VideoCoverModel._initialize — method (line 10)
  - Arguments: self

## Imports and inheritance

- video_cover_model -> frameworks.wulf (IMPORTS, line 2)
- video_cover_model.VideoCoverModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- VideoCoverModel.__init__ -> super().__init__ (line 8)
- VideoCoverModel.__init__ -> super (line 8)
- VideoCoverModel._initialize -> super()._initialize (line 11)
- VideoCoverModel._initialize -> super (line 11)
- VideoCoverModel._initialize -> self._addCommand (line 12)

## Attribute access

- super().__init__ [LOAD] (line 8)
- super()._initialize [LOAD] (line 11)
- self.onClick [STORE] (line 12)
- self._addCommand [LOAD] (line 12)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in VideoCoverModel._initialize (line 12)

## Name references

- super in VideoCoverModel.__init__ (line 8)
- VideoCoverModel in VideoCoverModel.__init__ (line 8)
- self in VideoCoverModel.__init__ (line 8)
- properties in VideoCoverModel.__init__ (line 8)
- commands in VideoCoverModel.__init__ (line 8)
- super in VideoCoverModel._initialize (line 11)
- VideoCoverModel in VideoCoverModel._initialize (line 11)
- self in VideoCoverModel._initialize (line 11)
- self in VideoCoverModel._initialize (line 12)
- self in VideoCoverModel._initialize (line 12)
