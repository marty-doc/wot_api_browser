# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/easy_tank_equip/shells_preset_model.pyc
- Source type: loose
- Package: 
- SHA-1: 50b8687fe79d60507840bf4559d1948d87fcd819
- Status: **BYTECODE_DECOMPILED**
- Module: shells_preset_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ShellsPresetType — class (line 7)
  - Bases: Enum
- ShellsPresetType.STANDARD — assignment (line 8)
- ShellsPresetType.ADVANCED — assignment (line 9)
- ShellsPresetModel — class (line 12)
  - Bases: PresetModel
- ShellsPresetModel.__slots__ — assignment (line 13)
- ShellsPresetModel.__init__ — method (line 15)
  - Arguments: self; properties; commands
  - Defaults: Num(n=7); Num(n=0)
- ShellsPresetModel.getType — method (line 18)
  - Arguments: self
- ShellsPresetModel.setType — method (line 21)
  - Arguments: self; value
- ShellsPresetModel.getItems — method (line 24)
  - Arguments: self
- ShellsPresetModel.setItems — method (line 27)
  - Arguments: self; value
- ShellsPresetModel.getItemsType — staticmethod (line 30)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ShellsPresetModel._initialize — method (line 34)
  - Arguments: self

## Imports and inheritance

- shells_preset_model -> enum (IMPORTS, line 2)
- shells_preset_model -> frameworks.wulf (IMPORTS, line 3)
- shells_preset_model -> gui.impl.gen.view_models.views.lobby.easy_tank_equip.common.preset_model (IMPORTS, line 4)
- shells_preset_model -> gui.impl.gen.view_models.views.lobby.easy_tank_equip.shells_preset_slot_model (IMPORTS, line 5)
- shells_preset_model.ShellsPresetType -> Enum (INHERITS, line 7)
- shells_preset_model.ShellsPresetModel -> PresetModel (INHERITS, line 12)

## Function and method calls

- ShellsPresetModel.__init__ -> super().__init__ (line 16)
- ShellsPresetModel.__init__ -> super (line 16)
- ShellsPresetModel.getType -> ShellsPresetType (line 19)
- ShellsPresetModel.getType -> self._getString (line 19)
- ShellsPresetModel.setType -> self._setString (line 22)
- ShellsPresetModel.getItems -> self._getArray (line 25)
- ShellsPresetModel.setItems -> self._setArray (line 28)
- ShellsPresetModel._initialize -> super()._initialize (line 35)
- ShellsPresetModel._initialize -> super (line 35)
- ShellsPresetModel._initialize -> self._addStringProperty (line 36)
- ShellsPresetModel._initialize -> self._addArrayProperty (line 37)
- ShellsPresetModel._initialize -> Array (line 37)

## Attribute access

- super().__init__ [LOAD] (line 16)
- self._getString [LOAD] (line 19)
- self._setString [LOAD] (line 22)
- value.value [LOAD] (line 22)
- self._getArray [LOAD] (line 25)
- self._setArray [LOAD] (line 28)
- super()._initialize [LOAD] (line 35)
- self._addStringProperty [LOAD] (line 36)
- self._addArrayProperty [LOAD] (line 37)

## Control flow and exception handling

- RETURN in ShellsPresetModel.getType (line 19)
- RETURN in ShellsPresetModel.getItems (line 25)
- RETURN in ShellsPresetModel.getItemsType (line 32)

## Name references

- super in ShellsPresetModel.__init__ (line 16)
- ShellsPresetModel in ShellsPresetModel.__init__ (line 16)
- self in ShellsPresetModel.__init__ (line 16)
- properties in ShellsPresetModel.__init__ (line 16)
- commands in ShellsPresetModel.__init__ (line 16)
- ShellsPresetType in ShellsPresetModel.getType (line 19)
- self in ShellsPresetModel.getType (line 19)
- self in ShellsPresetModel.setType (line 22)
- value in ShellsPresetModel.setType (line 22)
- self in ShellsPresetModel.getItems (line 25)
- self in ShellsPresetModel.setItems (line 28)
- value in ShellsPresetModel.setItems (line 28)
- ShellsPresetSlotModel in ShellsPresetModel.getItemsType (line 32)
- super in ShellsPresetModel._initialize (line 35)
- ShellsPresetModel in ShellsPresetModel._initialize (line 35)
- self in ShellsPresetModel._initialize (line 35)
- self in ShellsPresetModel._initialize (line 36)
- self in ShellsPresetModel._initialize (line 37)
- Array in ShellsPresetModel._initialize (line 37)
