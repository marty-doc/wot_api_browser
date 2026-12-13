# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/post_progression/post_progression_compare_model.pyc
- Source type: loose
- Package: 
- SHA-1: c38e8a4da605798571145041bca0cc5673bd76a5
- Status: **BYTECODE_DECOMPILED**
- Module: post_progression_compare_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PostProgressionCompareModel — class (line 4)
  - Bases: ViewModel
- PostProgressionCompareModel.__slots__ — assignment (line 5)
- PostProgressionCompareModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=3)
- PostProgressionCompareModel.getHasChanges — method (line 10)
  - Arguments: self
- PostProgressionCompareModel.setHasChanges — method (line 13)
  - Arguments: self; value
- PostProgressionCompareModel.getHasInitChanges — method (line 16)
  - Arguments: self
- PostProgressionCompareModel.setHasInitChanges — method (line 19)
  - Arguments: self; value
- PostProgressionCompareModel._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- post_progression_compare_model -> frameworks.wulf (IMPORTS, line 2)
- post_progression_compare_model.PostProgressionCompareModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- PostProgressionCompareModel.__init__ -> super().__init__ (line 8)
- PostProgressionCompareModel.__init__ -> super (line 8)
- PostProgressionCompareModel.getHasChanges -> self._getBool (line 11)
- PostProgressionCompareModel.setHasChanges -> self._setBool (line 14)
- PostProgressionCompareModel.getHasInitChanges -> self._getBool (line 17)
- PostProgressionCompareModel.setHasInitChanges -> self._setBool (line 20)
- PostProgressionCompareModel._initialize -> super()._initialize (line 23)
- PostProgressionCompareModel._initialize -> super (line 23)
- PostProgressionCompareModel._initialize -> self._addBoolProperty (line 24)
- PostProgressionCompareModel._initialize -> self._addBoolProperty (line 25)
- PostProgressionCompareModel._initialize -> self._addCommand (line 26)
- PostProgressionCompareModel._initialize -> self._addCommand (line 27)
- PostProgressionCompareModel._initialize -> self._addCommand (line 28)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getBool [LOAD] (line 11)
- self._setBool [LOAD] (line 14)
- self._getBool [LOAD] (line 17)
- self._setBool [LOAD] (line 20)
- super()._initialize [LOAD] (line 23)
- self._addBoolProperty [LOAD] (line 24)
- self._addBoolProperty [LOAD] (line 25)
- self.onApplyAction [STORE] (line 26)
- self._addCommand [LOAD] (line 26)
- self.onCancelAction [STORE] (line 27)
- self._addCommand [LOAD] (line 27)
- self.onResetAction [STORE] (line 28)
- self._addCommand [LOAD] (line 28)

## Control flow and exception handling

- RETURN in PostProgressionCompareModel.getHasChanges (line 11)
- RETURN in PostProgressionCompareModel.getHasInitChanges (line 17)
- ATTRIBUTE_ASSIGNMENT in PostProgressionCompareModel._initialize (line 26)
- ATTRIBUTE_ASSIGNMENT in PostProgressionCompareModel._initialize (line 27)
- ATTRIBUTE_ASSIGNMENT in PostProgressionCompareModel._initialize (line 28)

## Name references

- super in PostProgressionCompareModel.__init__ (line 8)
- PostProgressionCompareModel in PostProgressionCompareModel.__init__ (line 8)
- self in PostProgressionCompareModel.__init__ (line 8)
- properties in PostProgressionCompareModel.__init__ (line 8)
- commands in PostProgressionCompareModel.__init__ (line 8)
- self in PostProgressionCompareModel.getHasChanges (line 11)
- self in PostProgressionCompareModel.setHasChanges (line 14)
- value in PostProgressionCompareModel.setHasChanges (line 14)
- self in PostProgressionCompareModel.getHasInitChanges (line 17)
- self in PostProgressionCompareModel.setHasInitChanges (line 20)
- value in PostProgressionCompareModel.setHasInitChanges (line 20)
- super in PostProgressionCompareModel._initialize (line 23)
- PostProgressionCompareModel in PostProgressionCompareModel._initialize (line 23)
- self in PostProgressionCompareModel._initialize (line 23)
- self in PostProgressionCompareModel._initialize (line 24)
- False in PostProgressionCompareModel._initialize (line 24)
- self in PostProgressionCompareModel._initialize (line 25)
- False in PostProgressionCompareModel._initialize (line 25)
- self in PostProgressionCompareModel._initialize (line 26)
- self in PostProgressionCompareModel._initialize (line 26)
- self in PostProgressionCompareModel._initialize (line 27)
- self in PostProgressionCompareModel._initialize (line 27)
- self in PostProgressionCompareModel._initialize (line 28)
- self in PostProgressionCompareModel._initialize (line 28)
