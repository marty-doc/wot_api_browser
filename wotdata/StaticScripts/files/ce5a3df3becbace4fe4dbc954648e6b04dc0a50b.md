# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_economic_bonus_simple_tooltip_model.py
- Source type: loose
- Package: 
- SHA-1: 2ea8416abe73124e61e1765f9bc9eab9cd0b360b
- Status: **SOURCE_PARSED**
- Module: ho_economic_bonus_simple_tooltip_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- HoEconomicBonusSimpleTooltipModel — class (line 4)
  - Bases: ViewModel
- HoEconomicBonusSimpleTooltipModel.__slots__ — assignment (line 5)
- HoEconomicBonusSimpleTooltipModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- HoEconomicBonusSimpleTooltipModel.getHeader — method (line 10)
  - Arguments: self
- HoEconomicBonusSimpleTooltipModel.setHeader — method (line 13)
  - Arguments: self; value
- HoEconomicBonusSimpleTooltipModel.getBody — method (line 16)
  - Arguments: self
- HoEconomicBonusSimpleTooltipModel.setBody — method (line 19)
  - Arguments: self; value
- HoEconomicBonusSimpleTooltipModel._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- ho_economic_bonus_simple_tooltip_model -> frameworks.wulf (IMPORTS, line 2)
- ho_economic_bonus_simple_tooltip_model.HoEconomicBonusSimpleTooltipModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- HoEconomicBonusSimpleTooltipModel.__init__ -> super().__init__ (line 8)
- HoEconomicBonusSimpleTooltipModel.__init__ -> super (line 8)
- HoEconomicBonusSimpleTooltipModel.getHeader -> self._getString (line 11)
- HoEconomicBonusSimpleTooltipModel.setHeader -> self._setString (line 14)
- HoEconomicBonusSimpleTooltipModel.getBody -> self._getString (line 17)
- HoEconomicBonusSimpleTooltipModel.setBody -> self._setString (line 20)
- HoEconomicBonusSimpleTooltipModel._initialize -> super()._initialize (line 23)
- HoEconomicBonusSimpleTooltipModel._initialize -> super (line 23)
- HoEconomicBonusSimpleTooltipModel._initialize -> self._addStringProperty (line 24)
- HoEconomicBonusSimpleTooltipModel._initialize -> self._addStringProperty (line 25)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getString [LOAD] (line 11)
- self._setString [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- super()._initialize [LOAD] (line 23)
- self._addStringProperty [LOAD] (line 24)
- self._addStringProperty [LOAD] (line 25)

## Control flow and exception handling

- RETURN in HoEconomicBonusSimpleTooltipModel.getHeader (line 11)
- RETURN in HoEconomicBonusSimpleTooltipModel.getBody (line 17)

## Name references

- super in HoEconomicBonusSimpleTooltipModel.__init__ (line 8)
- HoEconomicBonusSimpleTooltipModel in HoEconomicBonusSimpleTooltipModel.__init__ (line 8)
- self in HoEconomicBonusSimpleTooltipModel.__init__ (line 8)
- properties in HoEconomicBonusSimpleTooltipModel.__init__ (line 8)
- commands in HoEconomicBonusSimpleTooltipModel.__init__ (line 8)
- self in HoEconomicBonusSimpleTooltipModel.getHeader (line 11)
- self in HoEconomicBonusSimpleTooltipModel.setHeader (line 14)
- value in HoEconomicBonusSimpleTooltipModel.setHeader (line 14)
- self in HoEconomicBonusSimpleTooltipModel.getBody (line 17)
- self in HoEconomicBonusSimpleTooltipModel.setBody (line 20)
- value in HoEconomicBonusSimpleTooltipModel.setBody (line 20)
- super in HoEconomicBonusSimpleTooltipModel._initialize (line 23)
- HoEconomicBonusSimpleTooltipModel in HoEconomicBonusSimpleTooltipModel._initialize (line 23)
- self in HoEconomicBonusSimpleTooltipModel._initialize (line 23)
- self in HoEconomicBonusSimpleTooltipModel._initialize (line 24)
- self in HoEconomicBonusSimpleTooltipModel._initialize (line 25)
