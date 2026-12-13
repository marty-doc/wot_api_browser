# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_resource_list_tooltip_model.py
- Source type: loose
- Package: 
- SHA-1: 511d973f54cf8e9dd2a8fa8cac4aaa943cdc7798
- Status: **SOURCE_PARSED**
- Module: ho_resource_list_tooltip_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- HoResourceListTooltipModel — class (line 4)
  - Bases: ViewModel
- HoResourceListTooltipModel.__slots__ — assignment (line 5)
- HoResourceListTooltipModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=0); Num(n=0)
- HoResourceListTooltipModel._initialize — method (line 10)
  - Arguments: self

## Imports and inheritance

- ho_resource_list_tooltip_model -> frameworks.wulf (IMPORTS, line 2)
- ho_resource_list_tooltip_model.HoResourceListTooltipModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- HoResourceListTooltipModel.__init__ -> super().__init__ (line 8)
- HoResourceListTooltipModel.__init__ -> super (line 8)
- HoResourceListTooltipModel._initialize -> super()._initialize (line 11)
- HoResourceListTooltipModel._initialize -> super (line 11)

## Attribute access

- super().__init__ [LOAD] (line 8)
- super()._initialize [LOAD] (line 11)

## Control flow and exception handling


## Name references

- super in HoResourceListTooltipModel.__init__ (line 8)
- HoResourceListTooltipModel in HoResourceListTooltipModel.__init__ (line 8)
- self in HoResourceListTooltipModel.__init__ (line 8)
- properties in HoResourceListTooltipModel.__init__ (line 8)
- commands in HoResourceListTooltipModel.__init__ (line 8)
- super in HoResourceListTooltipModel._initialize (line 11)
- HoResourceListTooltipModel in HoResourceListTooltipModel._initialize (line 11)
- self in HoResourceListTooltipModel._initialize (line 11)
