# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/tankman_skills_change_base_dialog_model.pyc
- Source type: loose
- Package: 
- SHA-1: f091318358078658b0c90868f23ddcd6b1c8e06d
- Status: **BYTECODE_DECOMPILED**
- Module: tankman_skills_change_base_dialog_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TankmanSkillsChangeBaseDialogModel — class (line 5)
  - Bases: DialogTemplateViewModel
- TankmanSkillsChangeBaseDialogModel.__slots__ — assignment (line 6)
- TankmanSkillsChangeBaseDialogModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=8); Num(n=2)
- TankmanSkillsChangeBaseDialogModel.tankmanBefore — property (line 11)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- TankmanSkillsChangeBaseDialogModel.getTankmanBeforeType — staticmethod (line 15)
  - Decorators: Name(id='staticmethod', ctx=Load())
- TankmanSkillsChangeBaseDialogModel.tankmanAfter — property (line 19)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- TankmanSkillsChangeBaseDialogModel.getTankmanAfterType — staticmethod (line 23)
  - Decorators: Name(id='staticmethod', ctx=Load())
- TankmanSkillsChangeBaseDialogModel._initialize — method (line 27)
  - Arguments: self

## Imports and inheritance

- tankman_skills_change_base_dialog_model -> gui.impl.gen.view_models.views.dialogs.dialog_template_view_model (IMPORTS, line 2)
- tankman_skills_change_base_dialog_model -> gui.impl.gen.view_models.views.lobby.crew.dialogs.dialog_tankman_with_skills_model (IMPORTS, line 3)
- tankman_skills_change_base_dialog_model.TankmanSkillsChangeBaseDialogModel -> DialogTemplateViewModel (INHERITS, line 5)

## Function and method calls

- TankmanSkillsChangeBaseDialogModel.__init__ -> super().__init__ (line 9)
- TankmanSkillsChangeBaseDialogModel.__init__ -> super (line 9)
- TankmanSkillsChangeBaseDialogModel.tankmanBefore -> self._getViewModel (line 13)
- TankmanSkillsChangeBaseDialogModel.tankmanAfter -> self._getViewModel (line 21)
- TankmanSkillsChangeBaseDialogModel._initialize -> super()._initialize (line 28)
- TankmanSkillsChangeBaseDialogModel._initialize -> super (line 28)
- TankmanSkillsChangeBaseDialogModel._initialize -> self._addViewModelProperty (line 29)
- TankmanSkillsChangeBaseDialogModel._initialize -> DialogTankmanWithSkillsModel (line 29)
- TankmanSkillsChangeBaseDialogModel._initialize -> self._addViewModelProperty (line 30)
- TankmanSkillsChangeBaseDialogModel._initialize -> DialogTankmanWithSkillsModel (line 30)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getViewModel [LOAD] (line 13)
- self._getViewModel [LOAD] (line 21)
- super()._initialize [LOAD] (line 28)
- self._addViewModelProperty [LOAD] (line 29)
- self._addViewModelProperty [LOAD] (line 30)

## Control flow and exception handling

- RETURN in TankmanSkillsChangeBaseDialogModel.tankmanBefore (line 13)
- RETURN in TankmanSkillsChangeBaseDialogModel.getTankmanBeforeType (line 17)
- RETURN in TankmanSkillsChangeBaseDialogModel.tankmanAfter (line 21)
- RETURN in TankmanSkillsChangeBaseDialogModel.getTankmanAfterType (line 25)

## Name references

- super in TankmanSkillsChangeBaseDialogModel.__init__ (line 9)
- TankmanSkillsChangeBaseDialogModel in TankmanSkillsChangeBaseDialogModel.__init__ (line 9)
- self in TankmanSkillsChangeBaseDialogModel.__init__ (line 9)
- properties in TankmanSkillsChangeBaseDialogModel.__init__ (line 9)
- commands in TankmanSkillsChangeBaseDialogModel.__init__ (line 9)
- self in TankmanSkillsChangeBaseDialogModel.tankmanBefore (line 13)
- DialogTankmanWithSkillsModel in TankmanSkillsChangeBaseDialogModel.getTankmanBeforeType (line 17)
- self in TankmanSkillsChangeBaseDialogModel.tankmanAfter (line 21)
- DialogTankmanWithSkillsModel in TankmanSkillsChangeBaseDialogModel.getTankmanAfterType (line 25)
- super in TankmanSkillsChangeBaseDialogModel._initialize (line 28)
- TankmanSkillsChangeBaseDialogModel in TankmanSkillsChangeBaseDialogModel._initialize (line 28)
- self in TankmanSkillsChangeBaseDialogModel._initialize (line 28)
- self in TankmanSkillsChangeBaseDialogModel._initialize (line 29)
- DialogTankmanWithSkillsModel in TankmanSkillsChangeBaseDialogModel._initialize (line 29)
- self in TankmanSkillsChangeBaseDialogModel._initialize (line 30)
- DialogTankmanWithSkillsModel in TankmanSkillsChangeBaseDialogModel._initialize (line 30)
