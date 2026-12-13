# Static script analysis

- Source: scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_stats_efficiency_param_model.pyc
- Source type: loose
- Package: 
- SHA-1: 09967c89984bb3f6b8f6f59235943d80709688b1
- Status: **BYTECODE_DECOMPILED**
- Module: fun_stats_efficiency_param_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- StatsValueType — class (line 5)
  - Bases: IntEnum
- StatsValueType.INTEGER — assignment (line 6)
- StatsValueType.FLOAT — assignment (line 7)
- FunStatsEfficiencyParamModel — class (line 10)
  - Bases: ViewModel
- FunStatsEfficiencyParamModel.__slots__ — assignment (line 11)
- FunStatsEfficiencyParamModel.__init__ — method (line 13)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- FunStatsEfficiencyParamModel.getValue — method (line 16)
  - Arguments: self
- FunStatsEfficiencyParamModel.setValue — method (line 19)
  - Arguments: self; value
- FunStatsEfficiencyParamModel.getParamValueType — method (line 22)
  - Arguments: self
- FunStatsEfficiencyParamModel.setParamValueType — method (line 25)
  - Arguments: self; value
- FunStatsEfficiencyParamModel._initialize — method (line 28)
  - Arguments: self

## Imports and inheritance

- fun_stats_efficiency_param_model -> enum (IMPORTS, line 2)
- fun_stats_efficiency_param_model -> frameworks.wulf (IMPORTS, line 3)
- fun_stats_efficiency_param_model.StatsValueType -> IntEnum (INHERITS, line 5)
- fun_stats_efficiency_param_model.FunStatsEfficiencyParamModel -> ViewModel (INHERITS, line 10)

## Function and method calls

- FunStatsEfficiencyParamModel.__init__ -> super().__init__ (line 14)
- FunStatsEfficiencyParamModel.__init__ -> super (line 14)
- FunStatsEfficiencyParamModel.getValue -> self._getReal (line 17)
- FunStatsEfficiencyParamModel.setValue -> self._setReal (line 20)
- FunStatsEfficiencyParamModel.getParamValueType -> StatsValueType (line 23)
- FunStatsEfficiencyParamModel.getParamValueType -> self._getNumber (line 23)
- FunStatsEfficiencyParamModel.setParamValueType -> self._setNumber (line 26)
- FunStatsEfficiencyParamModel._initialize -> super()._initialize (line 29)
- FunStatsEfficiencyParamModel._initialize -> super (line 29)
- FunStatsEfficiencyParamModel._initialize -> self._addRealProperty (line 30)
- FunStatsEfficiencyParamModel._initialize -> self._addNumberProperty (line 31)

## Attribute access

- super().__init__ [LOAD] (line 14)
- self._getReal [LOAD] (line 17)
- self._setReal [LOAD] (line 20)
- self._getNumber [LOAD] (line 23)
- self._setNumber [LOAD] (line 26)
- value.value [LOAD] (line 26)
- super()._initialize [LOAD] (line 29)
- self._addRealProperty [LOAD] (line 30)
- self._addNumberProperty [LOAD] (line 31)
- StatsValueType.INTEGER.value [LOAD] (line 31)
- StatsValueType.INTEGER [LOAD] (line 31)

## Control flow and exception handling

- RETURN in FunStatsEfficiencyParamModel.getValue (line 17)
- RETURN in FunStatsEfficiencyParamModel.getParamValueType (line 23)

## Name references

- super in FunStatsEfficiencyParamModel.__init__ (line 14)
- FunStatsEfficiencyParamModel in FunStatsEfficiencyParamModel.__init__ (line 14)
- self in FunStatsEfficiencyParamModel.__init__ (line 14)
- properties in FunStatsEfficiencyParamModel.__init__ (line 14)
- commands in FunStatsEfficiencyParamModel.__init__ (line 14)
- self in FunStatsEfficiencyParamModel.getValue (line 17)
- self in FunStatsEfficiencyParamModel.setValue (line 20)
- value in FunStatsEfficiencyParamModel.setValue (line 20)
- StatsValueType in FunStatsEfficiencyParamModel.getParamValueType (line 23)
- self in FunStatsEfficiencyParamModel.getParamValueType (line 23)
- self in FunStatsEfficiencyParamModel.setParamValueType (line 26)
- value in FunStatsEfficiencyParamModel.setParamValueType (line 26)
- super in FunStatsEfficiencyParamModel._initialize (line 29)
- FunStatsEfficiencyParamModel in FunStatsEfficiencyParamModel._initialize (line 29)
- self in FunStatsEfficiencyParamModel._initialize (line 29)
- self in FunStatsEfficiencyParamModel._initialize (line 30)
- self in FunStatsEfficiencyParamModel._initialize (line 31)
- StatsValueType in FunStatsEfficiencyParamModel._initialize (line 31)
