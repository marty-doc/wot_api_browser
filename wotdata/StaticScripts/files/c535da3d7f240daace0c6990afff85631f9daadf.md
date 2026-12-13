# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/shell_mechanic_subtypes_model.py
- Source type: loose
- Package: 
- SHA-1: fb7d981bf19bcbed76239ab8358f582128121219
- Status: **SOURCE_PARSED**
- Module: shell_mechanic_subtypes_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ShellMechanicSubtypesModel — class (line 5)
  - Bases: ViewModel
- ShellMechanicSubtypesModel.__slots__ — assignment (line 6)
- ShellMechanicSubtypesModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- ShellMechanicSubtypesModel.getMechanic — method (line 11)
  - Arguments: self
- ShellMechanicSubtypesModel.setMechanic — method (line 14)
  - Arguments: self; value
- ShellMechanicSubtypesModel.getColumnConfigs — method (line 17)
  - Arguments: self
- ShellMechanicSubtypesModel.setColumnConfigs — method (line 20)
  - Arguments: self; value
- ShellMechanicSubtypesModel.getColumnConfigsType — staticmethod (line 23)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ShellMechanicSubtypesModel._initialize — method (line 27)
  - Arguments: self

## Imports and inheritance

- shell_mechanic_subtypes_model -> frameworks.wulf (IMPORTS, line 2)
- shell_mechanic_subtypes_model -> gui.impl.gen.view_models.views.lobby.tank_setup.sub_views.shell_mechanic_column_config_model (IMPORTS, line 3)
- shell_mechanic_subtypes_model.ShellMechanicSubtypesModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- ShellMechanicSubtypesModel.__init__ -> super().__init__ (line 9)
- ShellMechanicSubtypesModel.__init__ -> super (line 9)
- ShellMechanicSubtypesModel.getMechanic -> self._getString (line 12)
- ShellMechanicSubtypesModel.setMechanic -> self._setString (line 15)
- ShellMechanicSubtypesModel.getColumnConfigs -> self._getArray (line 18)
- ShellMechanicSubtypesModel.setColumnConfigs -> self._setArray (line 21)
- ShellMechanicSubtypesModel._initialize -> super()._initialize (line 28)
- ShellMechanicSubtypesModel._initialize -> super (line 28)
- ShellMechanicSubtypesModel._initialize -> self._addStringProperty (line 29)
- ShellMechanicSubtypesModel._initialize -> self._addArrayProperty (line 30)
- ShellMechanicSubtypesModel._initialize -> Array (line 30)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getString [LOAD] (line 12)
- self._setString [LOAD] (line 15)
- self._getArray [LOAD] (line 18)
- self._setArray [LOAD] (line 21)
- super()._initialize [LOAD] (line 28)
- self._addStringProperty [LOAD] (line 29)
- self._addArrayProperty [LOAD] (line 30)

## Control flow and exception handling

- RETURN in ShellMechanicSubtypesModel.getMechanic (line 12)
- RETURN in ShellMechanicSubtypesModel.getColumnConfigs (line 18)
- RETURN in ShellMechanicSubtypesModel.getColumnConfigsType (line 25)

## Name references

- super in ShellMechanicSubtypesModel.__init__ (line 9)
- ShellMechanicSubtypesModel in ShellMechanicSubtypesModel.__init__ (line 9)
- self in ShellMechanicSubtypesModel.__init__ (line 9)
- properties in ShellMechanicSubtypesModel.__init__ (line 9)
- commands in ShellMechanicSubtypesModel.__init__ (line 9)
- self in ShellMechanicSubtypesModel.getMechanic (line 12)
- self in ShellMechanicSubtypesModel.setMechanic (line 15)
- value in ShellMechanicSubtypesModel.setMechanic (line 15)
- self in ShellMechanicSubtypesModel.getColumnConfigs (line 18)
- self in ShellMechanicSubtypesModel.setColumnConfigs (line 21)
- value in ShellMechanicSubtypesModel.setColumnConfigs (line 21)
- ShellMechanicColumnConfigModel in ShellMechanicSubtypesModel.getColumnConfigsType (line 25)
- super in ShellMechanicSubtypesModel._initialize (line 28)
- ShellMechanicSubtypesModel in ShellMechanicSubtypesModel._initialize (line 28)
- self in ShellMechanicSubtypesModel._initialize (line 28)
- self in ShellMechanicSubtypesModel._initialize (line 29)
- self in ShellMechanicSubtypesModel._initialize (line 30)
- Array in ShellMechanicSubtypesModel._initialize (line 30)
