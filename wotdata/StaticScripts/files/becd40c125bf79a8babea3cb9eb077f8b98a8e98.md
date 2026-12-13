# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/tankman_tooltip_view_model.pyc
- Source type: loose
- Package: 
- SHA-1: e8f097c69ed4c21cc272b788be00edad9ca561c3
- Status: **BYTECODE_DECOMPILED**
- Module: tankman_tooltip_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TankmanTooltipViewModel — class (line 4)
  - Bases: ViewModel
- TankmanTooltipViewModel.__slots__ — assignment (line 5)
- TankmanTooltipViewModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=5); Num(n=0)
- TankmanTooltipViewModel.getTitle — method (line 10)
  - Arguments: self
- TankmanTooltipViewModel.setTitle — method (line 13)
  - Arguments: self; value
- TankmanTooltipViewModel.getSubtitle — method (line 16)
  - Arguments: self
- TankmanTooltipViewModel.setSubtitle — method (line 19)
  - Arguments: self; value
- TankmanTooltipViewModel.getMainIcon — method (line 22)
  - Arguments: self
- TankmanTooltipViewModel.setMainIcon — method (line 25)
  - Arguments: self; value
- TankmanTooltipViewModel.getDescription — method (line 28)
  - Arguments: self
- TankmanTooltipViewModel.setDescription — method (line 31)
  - Arguments: self; value
- TankmanTooltipViewModel.getIconsTitle — method (line 34)
  - Arguments: self
- TankmanTooltipViewModel.setIconsTitle — method (line 37)
  - Arguments: self; value
- TankmanTooltipViewModel._initialize — method (line 40)
  - Arguments: self

## Imports and inheritance

- tankman_tooltip_view_model -> frameworks.wulf (IMPORTS, line 2)
- tankman_tooltip_view_model.TankmanTooltipViewModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- TankmanTooltipViewModel.__init__ -> super().__init__ (line 8)
- TankmanTooltipViewModel.__init__ -> super (line 8)
- TankmanTooltipViewModel.getTitle -> self._getString (line 11)
- TankmanTooltipViewModel.setTitle -> self._setString (line 14)
- TankmanTooltipViewModel.getSubtitle -> self._getString (line 17)
- TankmanTooltipViewModel.setSubtitle -> self._setString (line 20)
- TankmanTooltipViewModel.getMainIcon -> self._getString (line 23)
- TankmanTooltipViewModel.setMainIcon -> self._setString (line 26)
- TankmanTooltipViewModel.getDescription -> self._getString (line 29)
- TankmanTooltipViewModel.setDescription -> self._setString (line 32)
- TankmanTooltipViewModel.getIconsTitle -> self._getString (line 35)
- TankmanTooltipViewModel.setIconsTitle -> self._setString (line 38)
- TankmanTooltipViewModel._initialize -> super()._initialize (line 41)
- TankmanTooltipViewModel._initialize -> super (line 41)
- TankmanTooltipViewModel._initialize -> self._addStringProperty (line 42)
- TankmanTooltipViewModel._initialize -> self._addStringProperty (line 43)
- TankmanTooltipViewModel._initialize -> self._addStringProperty (line 44)
- TankmanTooltipViewModel._initialize -> self._addStringProperty (line 45)
- TankmanTooltipViewModel._initialize -> self._addStringProperty (line 46)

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

- RETURN in TankmanTooltipViewModel.getTitle (line 11)
- RETURN in TankmanTooltipViewModel.getSubtitle (line 17)
- RETURN in TankmanTooltipViewModel.getMainIcon (line 23)
- RETURN in TankmanTooltipViewModel.getDescription (line 29)
- RETURN in TankmanTooltipViewModel.getIconsTitle (line 35)

## Name references

- super in TankmanTooltipViewModel.__init__ (line 8)
- TankmanTooltipViewModel in TankmanTooltipViewModel.__init__ (line 8)
- self in TankmanTooltipViewModel.__init__ (line 8)
- properties in TankmanTooltipViewModel.__init__ (line 8)
- commands in TankmanTooltipViewModel.__init__ (line 8)
- self in TankmanTooltipViewModel.getTitle (line 11)
- self in TankmanTooltipViewModel.setTitle (line 14)
- value in TankmanTooltipViewModel.setTitle (line 14)
- self in TankmanTooltipViewModel.getSubtitle (line 17)
- self in TankmanTooltipViewModel.setSubtitle (line 20)
- value in TankmanTooltipViewModel.setSubtitle (line 20)
- self in TankmanTooltipViewModel.getMainIcon (line 23)
- self in TankmanTooltipViewModel.setMainIcon (line 26)
- value in TankmanTooltipViewModel.setMainIcon (line 26)
- self in TankmanTooltipViewModel.getDescription (line 29)
- self in TankmanTooltipViewModel.setDescription (line 32)
- value in TankmanTooltipViewModel.setDescription (line 32)
- self in TankmanTooltipViewModel.getIconsTitle (line 35)
- self in TankmanTooltipViewModel.setIconsTitle (line 38)
- value in TankmanTooltipViewModel.setIconsTitle (line 38)
- super in TankmanTooltipViewModel._initialize (line 41)
- TankmanTooltipViewModel in TankmanTooltipViewModel._initialize (line 41)
- self in TankmanTooltipViewModel._initialize (line 41)
- self in TankmanTooltipViewModel._initialize (line 42)
- self in TankmanTooltipViewModel._initialize (line 43)
- self in TankmanTooltipViewModel._initialize (line 44)
- self in TankmanTooltipViewModel._initialize (line 45)
- self in TankmanTooltipViewModel._initialize (line 46)
