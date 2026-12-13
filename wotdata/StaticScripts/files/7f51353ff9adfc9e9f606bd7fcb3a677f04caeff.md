# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_menu_gift_tooltip_model.py
- Source type: loose
- Package: 
- SHA-1: b43ffc1045464117fdb2b543931fa85ad9c74324
- Status: **SOURCE_PARSED**
- Module: ho_menu_gift_tooltip_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- HoMenuGiftTooltipModel — class (line 4)
  - Bases: ViewModel
- HoMenuGiftTooltipModel.__slots__ — assignment (line 5)
- HoMenuGiftTooltipModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=1); Num(n=0)
- HoMenuGiftTooltipModel.getCoinsCount — method (line 10)
  - Arguments: self
- HoMenuGiftTooltipModel.setCoinsCount — method (line 13)
  - Arguments: self; value
- HoMenuGiftTooltipModel._initialize — method (line 16)
  - Arguments: self

## Imports and inheritance

- ho_menu_gift_tooltip_model -> frameworks.wulf (IMPORTS, line 2)
- ho_menu_gift_tooltip_model.HoMenuGiftTooltipModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- HoMenuGiftTooltipModel.__init__ -> super().__init__ (line 8)
- HoMenuGiftTooltipModel.__init__ -> super (line 8)
- HoMenuGiftTooltipModel.getCoinsCount -> self._getNumber (line 11)
- HoMenuGiftTooltipModel.setCoinsCount -> self._setNumber (line 14)
- HoMenuGiftTooltipModel._initialize -> super()._initialize (line 17)
- HoMenuGiftTooltipModel._initialize -> super (line 17)
- HoMenuGiftTooltipModel._initialize -> self._addNumberProperty (line 18)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- super()._initialize [LOAD] (line 17)
- self._addNumberProperty [LOAD] (line 18)

## Control flow and exception handling

- RETURN in HoMenuGiftTooltipModel.getCoinsCount (line 11)

## Name references

- super in HoMenuGiftTooltipModel.__init__ (line 8)
- HoMenuGiftTooltipModel in HoMenuGiftTooltipModel.__init__ (line 8)
- self in HoMenuGiftTooltipModel.__init__ (line 8)
- properties in HoMenuGiftTooltipModel.__init__ (line 8)
- commands in HoMenuGiftTooltipModel.__init__ (line 8)
- self in HoMenuGiftTooltipModel.getCoinsCount (line 11)
- self in HoMenuGiftTooltipModel.setCoinsCount (line 14)
- value in HoMenuGiftTooltipModel.setCoinsCount (line 14)
- super in HoMenuGiftTooltipModel._initialize (line 17)
- HoMenuGiftTooltipModel in HoMenuGiftTooltipModel._initialize (line 17)
- self in HoMenuGiftTooltipModel._initialize (line 17)
- self in HoMenuGiftTooltipModel._initialize (line 18)
