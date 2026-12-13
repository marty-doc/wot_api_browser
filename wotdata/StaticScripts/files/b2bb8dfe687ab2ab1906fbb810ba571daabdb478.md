# Static script analysis

- Source: scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/last_update_tooltip_model.py
- Source type: loose
- Package: 
- SHA-1: c7d91069b5d34b4d9b95fde19bce14c8f7afd2ab
- Status: **SOURCE_PARSED**
- Module: last_update_tooltip_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- LastUpdateTooltipModel — class (line 4)
  - Bases: ViewModel
- LastUpdateTooltipModel.__slots__ — assignment (line 5)
- LastUpdateTooltipModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- LastUpdateTooltipModel.getLeaderboardUpdateTimestamp — method (line 10)
  - Arguments: self
- LastUpdateTooltipModel.setLeaderboardUpdateTimestamp — method (line 13)
  - Arguments: self; value
- LastUpdateTooltipModel.getDescription — method (line 16)
  - Arguments: self
- LastUpdateTooltipModel.setDescription — method (line 19)
  - Arguments: self; value
- LastUpdateTooltipModel._initialize — method (line 22)
  - Arguments: self

## Imports and inheritance

- last_update_tooltip_model -> frameworks.wulf (IMPORTS, line 2)
- last_update_tooltip_model.LastUpdateTooltipModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- LastUpdateTooltipModel.__init__ -> super().__init__ (line 8)
- LastUpdateTooltipModel.__init__ -> super (line 8)
- LastUpdateTooltipModel.getLeaderboardUpdateTimestamp -> self._getNumber (line 11)
- LastUpdateTooltipModel.setLeaderboardUpdateTimestamp -> self._setNumber (line 14)
- LastUpdateTooltipModel.getDescription -> self._getString (line 17)
- LastUpdateTooltipModel.setDescription -> self._setString (line 20)
- LastUpdateTooltipModel._initialize -> super()._initialize (line 23)
- LastUpdateTooltipModel._initialize -> super (line 23)
- LastUpdateTooltipModel._initialize -> self._addNumberProperty (line 24)
- LastUpdateTooltipModel._initialize -> self._addStringProperty (line 25)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- super()._initialize [LOAD] (line 23)
- self._addNumberProperty [LOAD] (line 24)
- self._addStringProperty [LOAD] (line 25)

## Control flow and exception handling

- RETURN in LastUpdateTooltipModel.getLeaderboardUpdateTimestamp (line 11)
- RETURN in LastUpdateTooltipModel.getDescription (line 17)

## Name references

- super in LastUpdateTooltipModel.__init__ (line 8)
- LastUpdateTooltipModel in LastUpdateTooltipModel.__init__ (line 8)
- self in LastUpdateTooltipModel.__init__ (line 8)
- properties in LastUpdateTooltipModel.__init__ (line 8)
- commands in LastUpdateTooltipModel.__init__ (line 8)
- self in LastUpdateTooltipModel.getLeaderboardUpdateTimestamp (line 11)
- self in LastUpdateTooltipModel.setLeaderboardUpdateTimestamp (line 14)
- value in LastUpdateTooltipModel.setLeaderboardUpdateTimestamp (line 14)
- self in LastUpdateTooltipModel.getDescription (line 17)
- self in LastUpdateTooltipModel.setDescription (line 20)
- value in LastUpdateTooltipModel.setDescription (line 20)
- super in LastUpdateTooltipModel._initialize (line 23)
- LastUpdateTooltipModel in LastUpdateTooltipModel._initialize (line 23)
- self in LastUpdateTooltipModel._initialize (line 23)
- self in LastUpdateTooltipModel._initialize (line 24)
- self in LastUpdateTooltipModel._initialize (line 25)
