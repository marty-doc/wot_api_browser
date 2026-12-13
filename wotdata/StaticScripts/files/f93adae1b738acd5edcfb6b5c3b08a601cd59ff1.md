# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/dialogs/hangar_name/name_change_dialog_model.pyc
- Source type: loose
- Package: 
- SHA-1: 7c3adc237c05b045d97816bbedb6587dec0ba7b7
- Status: **BYTECODE_DECOMPILED**
- Module: name_change_dialog_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- NameChangeDialogModel — class (line 5)
  - Bases: ViewModel
- NameChangeDialogModel.__slots__ — assignment (line 6)
- NameChangeDialogModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=2)
- NameChangeDialogModel.hangarName — property (line 11)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- NameChangeDialogModel.getHangarNameType — staticmethod (line 15)
  - Decorators: Name(id='staticmethod', ctx=Load())
- NameChangeDialogModel.getHasChanges — method (line 19)
  - Arguments: self
- NameChangeDialogModel.setHasChanges — method (line 22)
  - Arguments: self; value
- NameChangeDialogModel._initialize — method (line 25)
  - Arguments: self

## Imports and inheritance

- name_change_dialog_model -> frameworks.wulf (IMPORTS, line 2)
- name_change_dialog_model -> holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.components.ho_hangar_name_model (IMPORTS, line 3)
- name_change_dialog_model.NameChangeDialogModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- NameChangeDialogModel.__init__ -> super().__init__ (line 9)
- NameChangeDialogModel.__init__ -> super (line 9)
- NameChangeDialogModel.hangarName -> self._getViewModel (line 13)
- NameChangeDialogModel.getHasChanges -> self._getBool (line 20)
- NameChangeDialogModel.setHasChanges -> self._setBool (line 23)
- NameChangeDialogModel._initialize -> super()._initialize (line 26)
- NameChangeDialogModel._initialize -> super (line 26)
- NameChangeDialogModel._initialize -> self._addViewModelProperty (line 27)
- NameChangeDialogModel._initialize -> HoHangarNameModel (line 27)
- NameChangeDialogModel._initialize -> self._addBoolProperty (line 28)
- NameChangeDialogModel._initialize -> self._addCommand (line 29)
- NameChangeDialogModel._initialize -> self._addCommand (line 30)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getViewModel [LOAD] (line 13)
- self._getBool [LOAD] (line 20)
- self._setBool [LOAD] (line 23)
- super()._initialize [LOAD] (line 26)
- self._addViewModelProperty [LOAD] (line 27)
- self._addBoolProperty [LOAD] (line 28)
- self.onAccept [STORE] (line 29)
- self._addCommand [LOAD] (line 29)
- self.onCancel [STORE] (line 30)
- self._addCommand [LOAD] (line 30)

## Control flow and exception handling

- RETURN in NameChangeDialogModel.hangarName (line 13)
- RETURN in NameChangeDialogModel.getHangarNameType (line 17)
- RETURN in NameChangeDialogModel.getHasChanges (line 20)
- ATTRIBUTE_ASSIGNMENT in NameChangeDialogModel._initialize (line 29)
- ATTRIBUTE_ASSIGNMENT in NameChangeDialogModel._initialize (line 30)

## Name references

- super in NameChangeDialogModel.__init__ (line 9)
- NameChangeDialogModel in NameChangeDialogModel.__init__ (line 9)
- self in NameChangeDialogModel.__init__ (line 9)
- properties in NameChangeDialogModel.__init__ (line 9)
- commands in NameChangeDialogModel.__init__ (line 9)
- self in NameChangeDialogModel.hangarName (line 13)
- HoHangarNameModel in NameChangeDialogModel.getHangarNameType (line 17)
- self in NameChangeDialogModel.getHasChanges (line 20)
- self in NameChangeDialogModel.setHasChanges (line 23)
- value in NameChangeDialogModel.setHasChanges (line 23)
- super in NameChangeDialogModel._initialize (line 26)
- NameChangeDialogModel in NameChangeDialogModel._initialize (line 26)
- self in NameChangeDialogModel._initialize (line 26)
- self in NameChangeDialogModel._initialize (line 27)
- HoHangarNameModel in NameChangeDialogModel._initialize (line 27)
- self in NameChangeDialogModel._initialize (line 28)
- False in NameChangeDialogModel._initialize (line 28)
- self in NameChangeDialogModel._initialize (line 29)
- self in NameChangeDialogModel._initialize (line 29)
- self in NameChangeDialogModel._initialize (line 30)
- self in NameChangeDialogModel._initialize (line 30)
