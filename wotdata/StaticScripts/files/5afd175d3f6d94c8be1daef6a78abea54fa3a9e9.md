# Static script analysis

- Source: scripts/client/comp7/gui/impl/gen/view_models/views/lobby/tooltips/tournament_entry_point_tooltip_model.py
- Source type: loose
- Package: 
- SHA-1: 3acf4e9cf3f856d72f8047006309705daa6556ac
- Status: **SOURCE_PARSED**
- Module: tournament_entry_point_tooltip_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- TournamentState — class (line 6)
  - Bases: IntEnum
- TournamentState.STARTINGSOON — assignment (line 7)
- TournamentState.LIVE — assignment (line 8)
- TournamentState.BETWEENSHOWMATCHES — assignment (line 9)
- TournamentState.FINISHED — assignment (line 10)
- TournamentEntryPointTooltipModel — class (line 13)
  - Bases: ViewModel
- TournamentEntryPointTooltipModel.__slots__ — assignment (line 14)
- TournamentEntryPointTooltipModel.__init__ — method (line 16)
  - Arguments: self; properties; commands
  - Defaults: Num(n=6); Num(n=0)
- TournamentEntryPointTooltipModel.getTournamentName — method (line 19)
  - Arguments: self
- TournamentEntryPointTooltipModel.setTournamentName — method (line 22)
  - Arguments: self; value
- TournamentEntryPointTooltipModel.getState — method (line 25)
  - Arguments: self
- TournamentEntryPointTooltipModel.setState — method (line 28)
  - Arguments: self; value
- TournamentEntryPointTooltipModel.getTimeLeftUntilLiveMatch — method (line 31)
  - Arguments: self
- TournamentEntryPointTooltipModel.setTimeLeftUntilLiveMatch — method (line 34)
  - Arguments: self; value
- TournamentEntryPointTooltipModel.getTimeLeftUntilNextShowMatchDay — method (line 37)
  - Arguments: self
- TournamentEntryPointTooltipModel.setTimeLeftUntilNextShowMatchDay — method (line 40)
  - Arguments: self; value
- TournamentEntryPointTooltipModel.getStartTimestamp — method (line 43)
  - Arguments: self
- TournamentEntryPointTooltipModel.setStartTimestamp — method (line 46)
  - Arguments: self; value
- TournamentEntryPointTooltipModel.getEndTimestamp — method (line 49)
  - Arguments: self
- TournamentEntryPointTooltipModel.setEndTimestamp — method (line 52)
  - Arguments: self; value
- TournamentEntryPointTooltipModel._initialize — method (line 55)
  - Arguments: self

## Imports and inheritance

- tournament_entry_point_tooltip_model -> enum (IMPORTS, line 2)
- tournament_entry_point_tooltip_model -> comp7.gui.impl.gen.view_models.views.lobby.enums (IMPORTS, line 3)
- tournament_entry_point_tooltip_model -> frameworks.wulf (IMPORTS, line 4)
- tournament_entry_point_tooltip_model.TournamentState -> IntEnum (INHERITS, line 6)
- tournament_entry_point_tooltip_model.TournamentEntryPointTooltipModel -> ViewModel (INHERITS, line 13)

## Function and method calls

- TournamentEntryPointTooltipModel.__init__ -> super().__init__ (line 17)
- TournamentEntryPointTooltipModel.__init__ -> super (line 17)
- TournamentEntryPointTooltipModel.getTournamentName -> TournamentName (line 20)
- TournamentEntryPointTooltipModel.getTournamentName -> self._getString (line 20)
- TournamentEntryPointTooltipModel.setTournamentName -> self._setString (line 23)
- TournamentEntryPointTooltipModel.getState -> TournamentState (line 26)
- TournamentEntryPointTooltipModel.getState -> self._getNumber (line 26)
- TournamentEntryPointTooltipModel.setState -> self._setNumber (line 29)
- TournamentEntryPointTooltipModel.getTimeLeftUntilLiveMatch -> self._getNumber (line 32)
- TournamentEntryPointTooltipModel.setTimeLeftUntilLiveMatch -> self._setNumber (line 35)
- TournamentEntryPointTooltipModel.getTimeLeftUntilNextShowMatchDay -> self._getNumber (line 38)
- TournamentEntryPointTooltipModel.setTimeLeftUntilNextShowMatchDay -> self._setNumber (line 41)
- TournamentEntryPointTooltipModel.getStartTimestamp -> self._getNumber (line 44)
- TournamentEntryPointTooltipModel.setStartTimestamp -> self._setNumber (line 47)
- TournamentEntryPointTooltipModel.getEndTimestamp -> self._getNumber (line 50)
- TournamentEntryPointTooltipModel.setEndTimestamp -> self._setNumber (line 53)
- TournamentEntryPointTooltipModel._initialize -> super()._initialize (line 56)
- TournamentEntryPointTooltipModel._initialize -> super (line 56)
- TournamentEntryPointTooltipModel._initialize -> self._addStringProperty (line 57)
- TournamentEntryPointTooltipModel._initialize -> self._addNumberProperty (line 58)
- TournamentEntryPointTooltipModel._initialize -> self._addNumberProperty (line 59)
- TournamentEntryPointTooltipModel._initialize -> self._addNumberProperty (line 60)
- TournamentEntryPointTooltipModel._initialize -> self._addNumberProperty (line 61)
- TournamentEntryPointTooltipModel._initialize -> self._addNumberProperty (line 62)

## Attribute access

- super().__init__ [LOAD] (line 17)
- self._getString [LOAD] (line 20)
- self._setString [LOAD] (line 23)
- value.value [LOAD] (line 23)
- self._getNumber [LOAD] (line 26)
- self._setNumber [LOAD] (line 29)
- value.value [LOAD] (line 29)
- self._getNumber [LOAD] (line 32)
- self._setNumber [LOAD] (line 35)
- self._getNumber [LOAD] (line 38)
- self._setNumber [LOAD] (line 41)
- self._getNumber [LOAD] (line 44)
- self._setNumber [LOAD] (line 47)
- self._getNumber [LOAD] (line 50)
- self._setNumber [LOAD] (line 53)
- super()._initialize [LOAD] (line 56)
- self._addStringProperty [LOAD] (line 57)
- self._addNumberProperty [LOAD] (line 58)
- self._addNumberProperty [LOAD] (line 59)
- self._addNumberProperty [LOAD] (line 60)
- self._addNumberProperty [LOAD] (line 61)
- self._addNumberProperty [LOAD] (line 62)

## Control flow and exception handling

- RETURN in TournamentEntryPointTooltipModel.getTournamentName (line 20)
- RETURN in TournamentEntryPointTooltipModel.getState (line 26)
- RETURN in TournamentEntryPointTooltipModel.getTimeLeftUntilLiveMatch (line 32)
- RETURN in TournamentEntryPointTooltipModel.getTimeLeftUntilNextShowMatchDay (line 38)
- RETURN in TournamentEntryPointTooltipModel.getStartTimestamp (line 44)
- RETURN in TournamentEntryPointTooltipModel.getEndTimestamp (line 50)

## Name references

- super in TournamentEntryPointTooltipModel.__init__ (line 17)
- TournamentEntryPointTooltipModel in TournamentEntryPointTooltipModel.__init__ (line 17)
- self in TournamentEntryPointTooltipModel.__init__ (line 17)
- properties in TournamentEntryPointTooltipModel.__init__ (line 17)
- commands in TournamentEntryPointTooltipModel.__init__ (line 17)
- TournamentName in TournamentEntryPointTooltipModel.getTournamentName (line 20)
- self in TournamentEntryPointTooltipModel.getTournamentName (line 20)
- self in TournamentEntryPointTooltipModel.setTournamentName (line 23)
- value in TournamentEntryPointTooltipModel.setTournamentName (line 23)
- TournamentState in TournamentEntryPointTooltipModel.getState (line 26)
- self in TournamentEntryPointTooltipModel.getState (line 26)
- self in TournamentEntryPointTooltipModel.setState (line 29)
- value in TournamentEntryPointTooltipModel.setState (line 29)
- self in TournamentEntryPointTooltipModel.getTimeLeftUntilLiveMatch (line 32)
- self in TournamentEntryPointTooltipModel.setTimeLeftUntilLiveMatch (line 35)
- value in TournamentEntryPointTooltipModel.setTimeLeftUntilLiveMatch (line 35)
- self in TournamentEntryPointTooltipModel.getTimeLeftUntilNextShowMatchDay (line 38)
- self in TournamentEntryPointTooltipModel.setTimeLeftUntilNextShowMatchDay (line 41)
- value in TournamentEntryPointTooltipModel.setTimeLeftUntilNextShowMatchDay (line 41)
- self in TournamentEntryPointTooltipModel.getStartTimestamp (line 44)
- self in TournamentEntryPointTooltipModel.setStartTimestamp (line 47)
- value in TournamentEntryPointTooltipModel.setStartTimestamp (line 47)
- self in TournamentEntryPointTooltipModel.getEndTimestamp (line 50)
- self in TournamentEntryPointTooltipModel.setEndTimestamp (line 53)
- value in TournamentEntryPointTooltipModel.setEndTimestamp (line 53)
- super in TournamentEntryPointTooltipModel._initialize (line 56)
- TournamentEntryPointTooltipModel in TournamentEntryPointTooltipModel._initialize (line 56)
- self in TournamentEntryPointTooltipModel._initialize (line 56)
- self in TournamentEntryPointTooltipModel._initialize (line 57)
- self in TournamentEntryPointTooltipModel._initialize (line 58)
- self in TournamentEntryPointTooltipModel._initialize (line 59)
- self in TournamentEntryPointTooltipModel._initialize (line 60)
- self in TournamentEntryPointTooltipModel._initialize (line 61)
- self in TournamentEntryPointTooltipModel._initialize (line 62)
