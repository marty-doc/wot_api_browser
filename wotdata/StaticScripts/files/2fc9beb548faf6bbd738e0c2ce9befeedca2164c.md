# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/tabs/title_model.pyc
- Source type: loose
- Package: 
- SHA-1: 02566a1daa2cc436a7b2fae898fece63c8ca8bcf
- Status: **BYTECODE_DECOMPILED**
- Module: title_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TitleModel — class (line 4)
  - Bases: ViewModel
- TitleModel.__slots__ — assignment (line 5)
- TitleModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=5); Num(n=0)
- TitleModel.getTitle — method (line 10)
  - Arguments: self
- TitleModel.setTitle — method (line 13)
  - Arguments: self; value
- TitleModel.getSkillName — method (line 16)
  - Arguments: self
- TitleModel.setSkillName — method (line 19)
  - Arguments: self; value
- TitleModel.getRoleName — method (line 22)
  - Arguments: self
- TitleModel.setRoleName — method (line 25)
  - Arguments: self; value
- TitleModel.getSkillCustomName — method (line 28)
  - Arguments: self
- TitleModel.setSkillCustomName — method (line 31)
  - Arguments: self; value
- TitleModel.getIconName — method (line 34)
  - Arguments: self
- TitleModel.setIconName — method (line 37)
  - Arguments: self; value
- TitleModel._initialize — method (line 40)
  - Arguments: self

## Imports and inheritance

- title_model -> frameworks.wulf (IMPORTS, line 2)
- title_model.TitleModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- TitleModel.__init__ -> super().__init__ (line 8)
- TitleModel.__init__ -> super (line 8)
- TitleModel.getTitle -> self._getString (line 11)
- TitleModel.setTitle -> self._setString (line 14)
- TitleModel.getSkillName -> self._getString (line 17)
- TitleModel.setSkillName -> self._setString (line 20)
- TitleModel.getRoleName -> self._getString (line 23)
- TitleModel.setRoleName -> self._setString (line 26)
- TitleModel.getSkillCustomName -> self._getString (line 29)
- TitleModel.setSkillCustomName -> self._setString (line 32)
- TitleModel.getIconName -> self._getString (line 35)
- TitleModel.setIconName -> self._setString (line 38)
- TitleModel._initialize -> super()._initialize (line 41)
- TitleModel._initialize -> super (line 41)
- TitleModel._initialize -> self._addStringProperty (line 42)
- TitleModel._initialize -> self._addStringProperty (line 43)
- TitleModel._initialize -> self._addStringProperty (line 44)
- TitleModel._initialize -> self._addStringProperty (line 45)
- TitleModel._initialize -> self._addStringProperty (line 46)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- self._getString [LOAD] (line 23)
- self._setString [LOAD] (line 26)
- self._getString [LOAD] (line 29)
- self._setString [LOAD] (line 32)
- self._getString [LOAD] (line 35)
- self._setString [LOAD] (line 38)
- super()._initialize [LOAD] (line 41)
- self._addStringProperty [LOAD] (line 42)
- self._addStringProperty [LOAD] (line 43)
- self._addStringProperty [LOAD] (line 44)
- self._addStringProperty [LOAD] (line 45)
- self._addStringProperty [LOAD] (line 46)

## Control flow and exception handling

- RETURN in TitleModel.getTitle (line 11)
- RETURN in TitleModel.getSkillName (line 17)
- RETURN in TitleModel.getRoleName (line 23)
- RETURN in TitleModel.getSkillCustomName (line 29)
- RETURN in TitleModel.getIconName (line 35)

## Name references

- super in TitleModel.__init__ (line 8)
- TitleModel in TitleModel.__init__ (line 8)
- self in TitleModel.__init__ (line 8)
- properties in TitleModel.__init__ (line 8)
- commands in TitleModel.__init__ (line 8)
- self in TitleModel.getTitle (line 11)
- self in TitleModel.setTitle (line 14)
- value in TitleModel.setTitle (line 14)
- self in TitleModel.getSkillName (line 17)
- self in TitleModel.setSkillName (line 20)
- value in TitleModel.setSkillName (line 20)
- self in TitleModel.getRoleName (line 23)
- self in TitleModel.setRoleName (line 26)
- value in TitleModel.setRoleName (line 26)
- self in TitleModel.getSkillCustomName (line 29)
- self in TitleModel.setSkillCustomName (line 32)
- value in TitleModel.setSkillCustomName (line 32)
- self in TitleModel.getIconName (line 35)
- self in TitleModel.setIconName (line 38)
- value in TitleModel.setIconName (line 38)
- super in TitleModel._initialize (line 41)
- TitleModel in TitleModel._initialize (line 41)
- self in TitleModel._initialize (line 41)
- self in TitleModel._initialize (line 42)
- self in TitleModel._initialize (line 43)
- self in TitleModel._initialize (line 44)
- self in TitleModel._initialize (line 45)
- self in TitleModel._initialize (line 46)
