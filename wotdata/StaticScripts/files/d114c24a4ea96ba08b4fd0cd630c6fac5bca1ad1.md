# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/battle/prebattle_highlights/prebattle_highlights_player_stats_model.pyc
- Source type: loose
- Package: 
- SHA-1: 769a6c64784ffe2c93f485f90ad7208465137779
- Status: **BYTECODE_DECOMPILED**
- Module: prebattle_highlights_player_stats_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PrebattleHighlightsPlayerStatsModel — class (line 5)
  - Bases: ViewModel
- PrebattleHighlightsPlayerStatsModel.__slots__ — assignment (line 6)
- PrebattleHighlightsPlayerStatsModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- PrebattleHighlightsPlayerStatsModel.getVehId — method (line 11)
  - Arguments: self
- PrebattleHighlightsPlayerStatsModel.setVehId — method (line 14)
  - Arguments: self; value
- PrebattleHighlightsPlayerStatsModel.getStatsParams — method (line 17)
  - Arguments: self
- PrebattleHighlightsPlayerStatsModel.setStatsParams — method (line 20)
  - Arguments: self; value
- PrebattleHighlightsPlayerStatsModel.getStatsParamsType — staticmethod (line 23)
  - Decorators: Name(id='staticmethod', ctx=Load())
- PrebattleHighlightsPlayerStatsModel._initialize — method (line 27)
  - Arguments: self

## Imports and inheritance

- prebattle_highlights_player_stats_model -> frameworks.wulf (IMPORTS, line 2)
- prebattle_highlights_player_stats_model -> gui.impl.gen.view_models.views.battle.prebattle_highlights.stats_parameter_model (IMPORTS, line 3)
- prebattle_highlights_player_stats_model.PrebattleHighlightsPlayerStatsModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- PrebattleHighlightsPlayerStatsModel.__init__ -> super().__init__ (line 9)
- PrebattleHighlightsPlayerStatsModel.__init__ -> super (line 9)
- PrebattleHighlightsPlayerStatsModel.getVehId -> self._getNumber (line 12)
- PrebattleHighlightsPlayerStatsModel.setVehId -> self._setNumber (line 15)
- PrebattleHighlightsPlayerStatsModel.getStatsParams -> self._getArray (line 18)
- PrebattleHighlightsPlayerStatsModel.setStatsParams -> self._setArray (line 21)
- PrebattleHighlightsPlayerStatsModel._initialize -> super()._initialize (line 28)
- PrebattleHighlightsPlayerStatsModel._initialize -> super (line 28)
- PrebattleHighlightsPlayerStatsModel._initialize -> self._addNumberProperty (line 29)
- PrebattleHighlightsPlayerStatsModel._initialize -> self._addArrayProperty (line 30)
- PrebattleHighlightsPlayerStatsModel._initialize -> Array (line 30)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getNumber [LOAD] (line 12)
- self._setNumber [LOAD] (line 15)
- self._getArray [LOAD] (line 18)
- self._setArray [LOAD] (line 21)
- super()._initialize [LOAD] (line 28)
- self._addNumberProperty [LOAD] (line 29)
- self._addArrayProperty [LOAD] (line 30)

## Control flow and exception handling

- RETURN in PrebattleHighlightsPlayerStatsModel.getVehId (line 12)
- RETURN in PrebattleHighlightsPlayerStatsModel.getStatsParams (line 18)
- RETURN in PrebattleHighlightsPlayerStatsModel.getStatsParamsType (line 25)

## Name references

- super in PrebattleHighlightsPlayerStatsModel.__init__ (line 9)
- PrebattleHighlightsPlayerStatsModel in PrebattleHighlightsPlayerStatsModel.__init__ (line 9)
- self in PrebattleHighlightsPlayerStatsModel.__init__ (line 9)
- properties in PrebattleHighlightsPlayerStatsModel.__init__ (line 9)
- commands in PrebattleHighlightsPlayerStatsModel.__init__ (line 9)
- self in PrebattleHighlightsPlayerStatsModel.getVehId (line 12)
- self in PrebattleHighlightsPlayerStatsModel.setVehId (line 15)
- value in PrebattleHighlightsPlayerStatsModel.setVehId (line 15)
- self in PrebattleHighlightsPlayerStatsModel.getStatsParams (line 18)
- self in PrebattleHighlightsPlayerStatsModel.setStatsParams (line 21)
- value in PrebattleHighlightsPlayerStatsModel.setStatsParams (line 21)
- StatsParameterModel in PrebattleHighlightsPlayerStatsModel.getStatsParamsType (line 25)
- super in PrebattleHighlightsPlayerStatsModel._initialize (line 28)
- PrebattleHighlightsPlayerStatsModel in PrebattleHighlightsPlayerStatsModel._initialize (line 28)
- self in PrebattleHighlightsPlayerStatsModel._initialize (line 28)
- self in PrebattleHighlightsPlayerStatsModel._initialize (line 29)
- self in PrebattleHighlightsPlayerStatsModel._initialize (line 30)
- Array in PrebattleHighlightsPlayerStatsModel._initialize (line 30)
