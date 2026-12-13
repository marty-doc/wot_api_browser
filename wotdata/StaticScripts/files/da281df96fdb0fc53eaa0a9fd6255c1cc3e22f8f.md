# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/achievements/tooltips/kpi_tooltip_view_model.pyc
- Source type: loose
- Package: 
- SHA-1: 6b470fa16f994da4d8c0b43c9021a270cd596170
- Status: **BYTECODE_DECOMPILED**
- Module: kpi_tooltip_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- KpiTooltipViewModel — class (line 4)
  - Bases: ViewModel
- KpiTooltipViewModel.__slots__ — assignment (line 5)
- KpiTooltipViewModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=5); Num(n=0)
- KpiTooltipViewModel.getKpiType — method (line 10)
  - Arguments: self
- KpiTooltipViewModel.setKpiType — method (line 13)
  - Arguments: self; value
- KpiTooltipViewModel.getAvgValue — method (line 16)
  - Arguments: self
- KpiTooltipViewModel.setAvgValue — method (line 19)
  - Arguments: self; value
- KpiTooltipViewModel.getMaxValue — method (line 22)
  - Arguments: self
- KpiTooltipViewModel.setMaxValue — method (line 25)
  - Arguments: self; value
- KpiTooltipViewModel.getTankName — method (line 28)
  - Arguments: self
- KpiTooltipViewModel.setTankName — method (line 31)
  - Arguments: self; value
- KpiTooltipViewModel.getIsPremiumIGR — method (line 34)
  - Arguments: self
- KpiTooltipViewModel.setIsPremiumIGR — method (line 37)
  - Arguments: self; value
- KpiTooltipViewModel._initialize — method (line 40)
  - Arguments: self

## Imports and inheritance

- kpi_tooltip_view_model -> frameworks.wulf (IMPORTS, line 2)
- kpi_tooltip_view_model.KpiTooltipViewModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- KpiTooltipViewModel.__init__ -> super().__init__ (line 8)
- KpiTooltipViewModel.__init__ -> super (line 8)
- KpiTooltipViewModel.getKpiType -> self._getString (line 11)
- KpiTooltipViewModel.setKpiType -> self._setString (line 14)
- KpiTooltipViewModel.getAvgValue -> self._getString (line 17)
- KpiTooltipViewModel.setAvgValue -> self._setString (line 20)
- KpiTooltipViewModel.getMaxValue -> self._getString (line 23)
- KpiTooltipViewModel.setMaxValue -> self._setString (line 26)
- KpiTooltipViewModel.getTankName -> self._getString (line 29)
- KpiTooltipViewModel.setTankName -> self._setString (line 32)
- KpiTooltipViewModel.getIsPremiumIGR -> self._getBool (line 35)
- KpiTooltipViewModel.setIsPremiumIGR -> self._setBool (line 38)
- KpiTooltipViewModel._initialize -> super()._initialize (line 41)
- KpiTooltipViewModel._initialize -> super (line 41)
- KpiTooltipViewModel._initialize -> self._addStringProperty (line 42)
- KpiTooltipViewModel._initialize -> self._addStringProperty (line 43)
- KpiTooltipViewModel._initialize -> self._addStringProperty (line 44)
- KpiTooltipViewModel._initialize -> self._addStringProperty (line 45)
- KpiTooltipViewModel._initialize -> self._addBoolProperty (line 46)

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
- self._getBool [LOAD] (line 35)
- self._setBool [LOAD] (line 38)
- super()._initialize [LOAD] (line 41)
- self._addStringProperty [LOAD] (line 42)
- self._addStringProperty [LOAD] (line 43)
- self._addStringProperty [LOAD] (line 44)
- self._addStringProperty [LOAD] (line 45)
- self._addBoolProperty [LOAD] (line 46)

## Control flow and exception handling

- RETURN in KpiTooltipViewModel.getKpiType (line 11)
- RETURN in KpiTooltipViewModel.getAvgValue (line 17)
- RETURN in KpiTooltipViewModel.getMaxValue (line 23)
- RETURN in KpiTooltipViewModel.getTankName (line 29)
- RETURN in KpiTooltipViewModel.getIsPremiumIGR (line 35)

## Name references

- super in KpiTooltipViewModel.__init__ (line 8)
- KpiTooltipViewModel in KpiTooltipViewModel.__init__ (line 8)
- self in KpiTooltipViewModel.__init__ (line 8)
- properties in KpiTooltipViewModel.__init__ (line 8)
- commands in KpiTooltipViewModel.__init__ (line 8)
- self in KpiTooltipViewModel.getKpiType (line 11)
- self in KpiTooltipViewModel.setKpiType (line 14)
- value in KpiTooltipViewModel.setKpiType (line 14)
- self in KpiTooltipViewModel.getAvgValue (line 17)
- self in KpiTooltipViewModel.setAvgValue (line 20)
- value in KpiTooltipViewModel.setAvgValue (line 20)
- self in KpiTooltipViewModel.getMaxValue (line 23)
- self in KpiTooltipViewModel.setMaxValue (line 26)
- value in KpiTooltipViewModel.setMaxValue (line 26)
- self in KpiTooltipViewModel.getTankName (line 29)
- self in KpiTooltipViewModel.setTankName (line 32)
- value in KpiTooltipViewModel.setTankName (line 32)
- self in KpiTooltipViewModel.getIsPremiumIGR (line 35)
- self in KpiTooltipViewModel.setIsPremiumIGR (line 38)
- value in KpiTooltipViewModel.setIsPremiumIGR (line 38)
- super in KpiTooltipViewModel._initialize (line 41)
- KpiTooltipViewModel in KpiTooltipViewModel._initialize (line 41)
- self in KpiTooltipViewModel._initialize (line 41)
- self in KpiTooltipViewModel._initialize (line 42)
- self in KpiTooltipViewModel._initialize (line 43)
- self in KpiTooltipViewModel._initialize (line 44)
- self in KpiTooltipViewModel._initialize (line 45)
- self in KpiTooltipViewModel._initialize (line 46)
- False in KpiTooltipViewModel._initialize (line 46)
