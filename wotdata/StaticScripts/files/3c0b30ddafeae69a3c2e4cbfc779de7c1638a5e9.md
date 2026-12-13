# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/achievements/tooltips/battles_kpi_tooltip_view_model.pyc
- Source type: loose
- Package: 
- SHA-1: df5128add4a0c4dc399e6aa81b23c5733f385834
- Status: **BYTECODE_DECOMPILED**
- Module: battles_kpi_tooltip_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BattlesKpiTooltipViewModel — class (line 4)
  - Bases: ViewModel
- BattlesKpiTooltipViewModel.__slots__ — assignment (line 5)
- BattlesKpiTooltipViewModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=5); Num(n=0)
- BattlesKpiTooltipViewModel.getCountOfBattles — method (line 10)
  - Arguments: self
- BattlesKpiTooltipViewModel.setCountOfBattles — method (line 13)
  - Arguments: self; value
- BattlesKpiTooltipViewModel.getWins — method (line 16)
  - Arguments: self
- BattlesKpiTooltipViewModel.setWins — method (line 19)
  - Arguments: self; value
- BattlesKpiTooltipViewModel.getDefeat — method (line 22)
  - Arguments: self
- BattlesKpiTooltipViewModel.setDefeat — method (line 25)
  - Arguments: self; value
- BattlesKpiTooltipViewModel.getDraws — method (line 28)
  - Arguments: self
- BattlesKpiTooltipViewModel.setDraws — method (line 31)
  - Arguments: self; value
- BattlesKpiTooltipViewModel.getWinsPercent — method (line 34)
  - Arguments: self
- BattlesKpiTooltipViewModel.setWinsPercent — method (line 37)
  - Arguments: self; value
- BattlesKpiTooltipViewModel._initialize — method (line 40)
  - Arguments: self

## Imports and inheritance

- battles_kpi_tooltip_view_model -> frameworks.wulf (IMPORTS, line 2)
- battles_kpi_tooltip_view_model.BattlesKpiTooltipViewModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- BattlesKpiTooltipViewModel.__init__ -> super().__init__ (line 8)
- BattlesKpiTooltipViewModel.__init__ -> super (line 8)
- BattlesKpiTooltipViewModel.getCountOfBattles -> self._getString (line 11)
- BattlesKpiTooltipViewModel.setCountOfBattles -> self._setString (line 14)
- BattlesKpiTooltipViewModel.getWins -> self._getString (line 17)
- BattlesKpiTooltipViewModel.setWins -> self._setString (line 20)
- BattlesKpiTooltipViewModel.getDefeat -> self._getString (line 23)
- BattlesKpiTooltipViewModel.setDefeat -> self._setString (line 26)
- BattlesKpiTooltipViewModel.getDraws -> self._getString (line 29)
- BattlesKpiTooltipViewModel.setDraws -> self._setString (line 32)
- BattlesKpiTooltipViewModel.getWinsPercent -> self._getString (line 35)
- BattlesKpiTooltipViewModel.setWinsPercent -> self._setString (line 38)
- BattlesKpiTooltipViewModel._initialize -> super()._initialize (line 41)
- BattlesKpiTooltipViewModel._initialize -> super (line 41)
- BattlesKpiTooltipViewModel._initialize -> self._addStringProperty (line 42)
- BattlesKpiTooltipViewModel._initialize -> self._addStringProperty (line 43)
- BattlesKpiTooltipViewModel._initialize -> self._addStringProperty (line 44)
- BattlesKpiTooltipViewModel._initialize -> self._addStringProperty (line 45)
- BattlesKpiTooltipViewModel._initialize -> self._addStringProperty (line 46)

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

- RETURN in BattlesKpiTooltipViewModel.getCountOfBattles (line 11)
- RETURN in BattlesKpiTooltipViewModel.getWins (line 17)
- RETURN in BattlesKpiTooltipViewModel.getDefeat (line 23)
- RETURN in BattlesKpiTooltipViewModel.getDraws (line 29)
- RETURN in BattlesKpiTooltipViewModel.getWinsPercent (line 35)

## Name references

- super in BattlesKpiTooltipViewModel.__init__ (line 8)
- BattlesKpiTooltipViewModel in BattlesKpiTooltipViewModel.__init__ (line 8)
- self in BattlesKpiTooltipViewModel.__init__ (line 8)
- properties in BattlesKpiTooltipViewModel.__init__ (line 8)
- commands in BattlesKpiTooltipViewModel.__init__ (line 8)
- self in BattlesKpiTooltipViewModel.getCountOfBattles (line 11)
- self in BattlesKpiTooltipViewModel.setCountOfBattles (line 14)
- value in BattlesKpiTooltipViewModel.setCountOfBattles (line 14)
- self in BattlesKpiTooltipViewModel.getWins (line 17)
- self in BattlesKpiTooltipViewModel.setWins (line 20)
- value in BattlesKpiTooltipViewModel.setWins (line 20)
- self in BattlesKpiTooltipViewModel.getDefeat (line 23)
- self in BattlesKpiTooltipViewModel.setDefeat (line 26)
- value in BattlesKpiTooltipViewModel.setDefeat (line 26)
- self in BattlesKpiTooltipViewModel.getDraws (line 29)
- self in BattlesKpiTooltipViewModel.setDraws (line 32)
- value in BattlesKpiTooltipViewModel.setDraws (line 32)
- self in BattlesKpiTooltipViewModel.getWinsPercent (line 35)
- self in BattlesKpiTooltipViewModel.setWinsPercent (line 38)
- value in BattlesKpiTooltipViewModel.setWinsPercent (line 38)
- super in BattlesKpiTooltipViewModel._initialize (line 41)
- BattlesKpiTooltipViewModel in BattlesKpiTooltipViewModel._initialize (line 41)
- self in BattlesKpiTooltipViewModel._initialize (line 41)
- self in BattlesKpiTooltipViewModel._initialize (line 42)
- self in BattlesKpiTooltipViewModel._initialize (line 43)
- self in BattlesKpiTooltipViewModel._initialize (line 44)
- self in BattlesKpiTooltipViewModel._initialize (line 45)
- self in BattlesKpiTooltipViewModel._initialize (line 46)
