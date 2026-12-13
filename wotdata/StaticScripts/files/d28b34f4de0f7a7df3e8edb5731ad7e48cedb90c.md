# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/tooltips/synergy_tooltip_model.py
- Source type: loose
- Package: 
- SHA-1: 630142c3547480454bca7c033b701bf3d98b3c47
- Status: **SOURCE_PARSED**
- Module: synergy_tooltip_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SynergyTooltipModel — class (line 4)
  - Bases: ViewModel
- SynergyTooltipModel.__slots__ — assignment (line 5)
- SynergyTooltipModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=1); Num(n=0)
- SynergyTooltipModel.getProgress — method (line 10)
  - Arguments: self
- SynergyTooltipModel.setProgress — method (line 13)
  - Arguments: self; value
- SynergyTooltipModel._initialize — method (line 16)
  - Arguments: self

## Imports and inheritance

- synergy_tooltip_model -> frameworks.wulf (IMPORTS, line 2)
- synergy_tooltip_model.SynergyTooltipModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- SynergyTooltipModel.__init__ -> super().__init__ (line 8)
- SynergyTooltipModel.__init__ -> super (line 8)
- SynergyTooltipModel.getProgress -> self._getNumber (line 11)
- SynergyTooltipModel.setProgress -> self._setNumber (line 14)
- SynergyTooltipModel._initialize -> super()._initialize (line 17)
- SynergyTooltipModel._initialize -> super (line 17)
- SynergyTooltipModel._initialize -> self._addNumberProperty (line 18)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- super()._initialize [LOAD] (line 17)
- self._addNumberProperty [LOAD] (line 18)

## Control flow and exception handling

- RETURN in SynergyTooltipModel.getProgress (line 11)

## Name references

- super in SynergyTooltipModel.__init__ (line 8)
- SynergyTooltipModel in SynergyTooltipModel.__init__ (line 8)
- self in SynergyTooltipModel.__init__ (line 8)
- properties in SynergyTooltipModel.__init__ (line 8)
- commands in SynergyTooltipModel.__init__ (line 8)
- self in SynergyTooltipModel.getProgress (line 11)
- self in SynergyTooltipModel.setProgress (line 14)
- value in SynergyTooltipModel.setProgress (line 14)
- super in SynergyTooltipModel._initialize (line 17)
- SynergyTooltipModel in SynergyTooltipModel._initialize (line 17)
- self in SynergyTooltipModel._initialize (line 17)
- self in SynergyTooltipModel._initialize (line 18)
