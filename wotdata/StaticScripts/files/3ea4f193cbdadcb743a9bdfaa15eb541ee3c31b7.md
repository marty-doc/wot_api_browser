# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/detailed_personal_efficiency_item_model.pyc
- Source type: loose
- Package: 
- SHA-1: 27a88f1a82e0df0f51aa03f9961af474d79676d2
- Status: **BYTECODE_DECOMPILED**
- Module: detailed_personal_efficiency_item_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- DetailedPersonalEfficiencyItemModel — class (line 4)
  - Bases: ViewModel
- DetailedPersonalEfficiencyItemModel.__slots__ — assignment (line 5)
- DetailedPersonalEfficiencyItemModel.KILLED — assignment (line 6)
- DetailedPersonalEfficiencyItemModel.SPOTTED — assignment (line 7)
- DetailedPersonalEfficiencyItemModel.DAMAGE_DEALT — assignment (line 8)
- DetailedPersonalEfficiencyItemModel.PIERCINGS — assignment (line 9)
- DetailedPersonalEfficiencyItemModel.STUN — assignment (line 10)
- DetailedPersonalEfficiencyItemModel.STUN_COUNT — assignment (line 11)
- DetailedPersonalEfficiencyItemModel.DAMAGE_ASSISTED — assignment (line 12)
- DetailedPersonalEfficiencyItemModel.CRITICAL_DAMAGE — assignment (line 13)
- DetailedPersonalEfficiencyItemModel.DAMAGE_BLOCKED_BY_ARMOR — assignment (line 14)
- DetailedPersonalEfficiencyItemModel.RICKOCHETS_RECEIVED — assignment (line 15)
- DetailedPersonalEfficiencyItemModel.NO_DAMAGE_DIRECT_HITS_RECIEVEVD — assignment (line 16)
- DetailedPersonalEfficiencyItemModel.__init__ — method (line 18)
  - Arguments: self; properties; commands
  - Defaults: Num(n=2); Num(n=0)
- DetailedPersonalEfficiencyItemModel.getParamType — method (line 21)
  - Arguments: self
- DetailedPersonalEfficiencyItemModel.setParamType — method (line 24)
  - Arguments: self; value
- DetailedPersonalEfficiencyItemModel.getValue — method (line 27)
  - Arguments: self
- DetailedPersonalEfficiencyItemModel.setValue — method (line 30)
  - Arguments: self; value
- DetailedPersonalEfficiencyItemModel._initialize — method (line 33)
  - Arguments: self

## Imports and inheritance

- detailed_personal_efficiency_item_model -> frameworks.wulf (IMPORTS, line 2)
- detailed_personal_efficiency_item_model.DetailedPersonalEfficiencyItemModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- DetailedPersonalEfficiencyItemModel.__init__ -> super().__init__ (line 19)
- DetailedPersonalEfficiencyItemModel.__init__ -> super (line 19)
- DetailedPersonalEfficiencyItemModel.getParamType -> self._getString (line 22)
- DetailedPersonalEfficiencyItemModel.setParamType -> self._setString (line 25)
- DetailedPersonalEfficiencyItemModel.getValue -> self._getNumber (line 28)
- DetailedPersonalEfficiencyItemModel.setValue -> self._setNumber (line 31)
- DetailedPersonalEfficiencyItemModel._initialize -> super()._initialize (line 34)
- DetailedPersonalEfficiencyItemModel._initialize -> super (line 34)
- DetailedPersonalEfficiencyItemModel._initialize -> self._addStringProperty (line 35)
- DetailedPersonalEfficiencyItemModel._initialize -> self._addNumberProperty (line 36)

## Attribute access

- super().__init__ [LOAD] (line 19)
- self._getString [LOAD] (line 22)
- self._setString [LOAD] (line 25)
- self._getNumber [LOAD] (line 28)
- self._setNumber [LOAD] (line 31)
- super()._initialize [LOAD] (line 34)
- self._addStringProperty [LOAD] (line 35)
- self._addNumberProperty [LOAD] (line 36)

## Control flow and exception handling

- RETURN in DetailedPersonalEfficiencyItemModel.getParamType (line 22)
- RETURN in DetailedPersonalEfficiencyItemModel.getValue (line 28)

## Name references

- super in DetailedPersonalEfficiencyItemModel.__init__ (line 19)
- DetailedPersonalEfficiencyItemModel in DetailedPersonalEfficiencyItemModel.__init__ (line 19)
- self in DetailedPersonalEfficiencyItemModel.__init__ (line 19)
- properties in DetailedPersonalEfficiencyItemModel.__init__ (line 19)
- commands in DetailedPersonalEfficiencyItemModel.__init__ (line 19)
- self in DetailedPersonalEfficiencyItemModel.getParamType (line 22)
- self in DetailedPersonalEfficiencyItemModel.setParamType (line 25)
- value in DetailedPersonalEfficiencyItemModel.setParamType (line 25)
- self in DetailedPersonalEfficiencyItemModel.getValue (line 28)
- self in DetailedPersonalEfficiencyItemModel.setValue (line 31)
- value in DetailedPersonalEfficiencyItemModel.setValue (line 31)
- super in DetailedPersonalEfficiencyItemModel._initialize (line 34)
- DetailedPersonalEfficiencyItemModel in DetailedPersonalEfficiencyItemModel._initialize (line 34)
- self in DetailedPersonalEfficiencyItemModel._initialize (line 34)
- self in DetailedPersonalEfficiencyItemModel._initialize (line 35)
- self in DetailedPersonalEfficiencyItemModel._initialize (line 36)
